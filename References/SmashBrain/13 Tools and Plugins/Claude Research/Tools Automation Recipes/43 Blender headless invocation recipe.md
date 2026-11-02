---
title: "Blender headless invocation recipe"
tags: [tools, blender, headless, python, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Blender headless invocation recipe

## Purpose
Run Blender with no window, so build, export, render and audit scripts behave the same every time and leave files and receipts behind. That is more reliable than driving the live Blender UI through MCP. This note puts the documented flags together with this PC's hard-won launcher.

## Mechanism (documented flags, Blender manual "Command Line Arguments")
- `-b` / `--background`: no UI.
- `-P <file>` / `--python <file>`: run a script. `--python-expr` runs an expression instead.
- `--python-exit-code <code>`: the exit status when the Python script raises an error. Without it, Blender can exit 0 after an exception.
- `--factory-startup`: ignore the user's startup file and preferences, so add-ons and settings don't leak in.
- `-Y` / `--disable-autoexec`: don't run scripts embedded in opened `.blend` files. This is a security measure for files from elsewhere.
- `--addons <a,b>`: enable specific add-ons for the run.
- Render: `-o <path>` (output), `-f <frame>`, `-s` and `-e` (range), `-a` (animation), `-E <engine>`, `-F <format>`.
- **Order matters:** arguments are processed left to right. Set `-o` before `-f`, and the `.blend` path before render flags.
- Everything after `--` is ignored by Blender and left for the script (`sys.argv[sys.argv.index('--') + 1:]`).
- Logging: `--log`, `--log-level` and `--log-file`.

## This PC's launcher (proven in the Skins327 pipeline)
`Blender/Skins327/_lib/run.cmd`:
```bat
start "" /b /wait /affinity FFFF0000 "C:\Program Files\Blender Foundation\Blender 4.4\blender.exe" -b --factory-startup --python "%~1" -- %2 %3 %4 %5 %6 %7 %8
```
The affinity mask pins Blender to the efficiency cores, because the file records that "this PC's P-cores crash Blender's Python". **Keep the affinity on this machine.** Missing it brings back crashes that look like script bugs.

The toolkit's documented form adds the safety flags:
```powershell
& 'C:\Program Files\Blender Foundation\Blender 4.4\blender.exe' --background --factory-startup --disable-autoexec 'C:\abs\take.blend' --python-exit-code 1 --python '.\scripts\blender_evidence.py' -- 'C:\abs\audit.json' 'C:\abs\report.json'
```

## Recommended merged launcher (proposal)
```bat
@echo off
rem usage: blender_run.cmd <abs script.py> [script args...]
start "" /b /wait /affinity FFFF0000 "C:\Program Files\Blender Foundation\Blender 4.4\blender.exe" -b --factory-startup --disable-autoexec --python-exit-code 1 --python "%~1" -- %2 %3 %4 %5 %6 %7 %8
echo exit=%ERRORLEVEL%
```
Check that `start /wait` passes Blender's exit code through to `%ERRORLEVEL%` before relying on it in automation. That is unverified.

## Script skeleton
```python
import bpy, sys, json, os
args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
out = os.path.abspath(args[0])
print("BLENDER", bpy.app.version_string)  # receipt: real version, not assumed (note 50)
# ... build / export / render ...
json.dump({"ok": True, "version": bpy.app.version_string}, open(os.path.join(out, "receipt.json"), "w"))
print("RUN OK")
```
Print a unique `... OK` line and filter output for it. `go.ps1` does exactly this with `Select-String -Pattern "S327 BUILD|Error|Traceback"`.

## Applying it to SMASH
- **Prefer headless runs for every reproducible step:** builds (`<Skin>/src/build.py`), renders, import round-trips and evidence audits. Use the live Blender MCP only for interactive inspection, with a `look` at the result.
- **Use a fresh output folder per run** (toolkit rule) and keep receipts.

## Failure checklist
- No `--python-exit-code`, so failures report success.
- No `--factory-startup`, so the user's add-ons change results.
- Opening downloaded `.blend` files without `--disable-autoexec`.
- Missing the CPU affinity on this PC.
- Arguments in the wrong order (render flags before the `.blend`).
- Relative paths: Blender's working directory may differ, so use absolute paths.
- Running Blender while the owner's interactive Blender is busy on a heavy file, which competes for memory.

## Sources
- Blender manual, `advanced/command_line/arguments.rst` (bundled with the Blender MCP extension; flags listed and read 2026-10-25).
- `Blender/Skins327/_lib/run.cmd` and `go.ps1` (local, read).
- SmashProductionToolkit README (`Blender/SmashProductionToolkit/README.md`): tested commands in Blender 4.4.3.

## Evidence limits
This track didn't run Blender (track rule). The flags are documented, the launcher is proven by the project's past outputs, and the merged launcher is unrun.

## Next exercise
Run the merged launcher on a script that raises an error deliberately. Confirm `exit=1`, then a clean script gives `exit=0`.

Related: [Track P index](INDEX.md) · [44 build scripts](44%20bpy%20build%20script%20structure.md) · [50 drift gate](50%20Blender%20version%20and%20API%20drift%20gate.md) · [Blender pipeline](../../../05%20Models%20and%20Materials/Production%20Guides/Blender%20pipeline.md)
