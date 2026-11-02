---
title: "Studio command line - RunScript smoke tests and API dump"
tags: [tools, studio, cli, testing, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Studio command line: RunScript smoke tests and API dump

## Purpose
Use the documented Studio command-line arguments to:
- open the right place or script;
- run a Luau file headlessly against a place file and capture its output to disk;
- dump the engine API to JSON for offline lookups.

This note also corrects the vault's launch gotcha.

## Mechanism (documented arguments)
The executable is `%localappdata%\Roblox\Versions\<version>\RobloxStudioBeta.exe`. Arguments use a **double-dash** prefix, are case-insensitive, and quoted paths are required when they contain spaces. Run from a command line, Studio writes verbose logs to stdout.
- **Open a published place:** `--task EditPlace --placeId <id> --universeId <id>`. Older versions open with `--task EditPlaceRevision --placeVersion <n>`. Optional `--targetInstanceId <guid>` focuses an instance.
- **Open a local file:** `--task EditFile --localPlaceFile "<abs path>"`, or the path as the first argument.
- **Open a script:** add `--openScriptPath Workspace/Folder/Script` (slash separators, require-by-string semantics) or `--openScriptFromId <uniqueId>`, with optional `--startLine`, `--endLine`, `--startCharacter` and `--endCharacter`.
- **Run a script:** `--task RunScript --runScriptFile <abs .luau>`, with optional `--outputFile <path>` and `--quitAfterExecution`. Add `--localPlaceFile`, or `--placeId` with `--universeId`, to choose the place. Otherwise it runs in an empty baseplate. The script runs at **command-bar permission level**.
- **API dump:** `--api <path>` (the scripting API), `--fullApi <path>`, or `--apiV2 <path>`. Each writes JSON and exits.
- **Try an asset:** `--task TryAsset --assetId <id>`.

Undocumented arguments are internal and can change.

## Correction to the vault
Project memory says the "`-placeId` exe flag fails". The documented form is `--placeId` with **two** dashes, together with `--universeId` and `--task`. The memory's working alternative, the `roblox-studio:` protocol URL launched with Start-Process, stays valid. Don't launch either form during research.

## Recipe 1: offline smoke test of a saved copy (PowerShell)
Use this only on a **copy** saved by the owner, never on the live cloud place:
```powershell
$studio = Get-ChildItem "$env:LOCALAPPDATA\Roblox\Versions" -Recurse -Filter RobloxStudioBeta.exe | Sort-Object LastWriteTime -Descending | Select-Object -First 1
& $studio.FullName --task RunScript --localPlaceFile "C:\work\smash_copy.rbxl" --runScriptFile "C:\work\smoke.luau" --outputFile "C:\work\smoke.log" --quitAfterExecution
```
`smoke.luau` example (command-bar level, read-only):
```lua
local bad = {}
for _, s in game:GetDescendants() do
    if s:IsA("LuaSourceContainer") and #s.Source > 195000 then table.insert(bad, s:GetFullName()) end
end
print("SMOKE scripts_over_limit=" .. #bad)
for _, p in bad do print("  " .. p) end
```

## Recipe 2: API dump for offline lookups
```powershell
& $studio.FullName --apiV2 "C:\work\api_v2.json"
```
Then use Python to check that a property exists before writing code, for example `ParticleEmitter.FlipbookLayout`. This avoids inventing APIs, which the owner's rules forbid.

## Applying it to SMASH
- A RunScript smoke test is a no-network check of a saved copy: script size limits, missing modules, or `QAUlt188`-style director checks (when they don't need physics).
- The jest-roblox-cli `studio-cli` backend uses this same RunScript interface ([42](42%20jest-roblox-cli%20and%20Jest-Lua%20backends.md)).
- **Do not run it while the owner's Studio is open on the live place.** It launches another Studio instance, and the memory warns about duplicate instances and focus theft. Schedule it with the owner.

## Failure checklist
- Single-dash flags.
- A relative script path (it must be absolute).
- Pointing at the live place id. A command-bar-level script plus a later accidental save could change production.
- Forgetting `--quitAfterExecution`, which leaves a hidden Studio running.
- Picking an old Versions folder. Sort by date, or read the shortcut target.
- Expecting physics or Play behaviour. RunScript runs at command-bar level after load, not in a Play session.

## Sources
- [Studio command-line interface](https://create.roblox.com/docs/studio/cli): raw markdown from creator-docs, read in full 2026-10-25.
- Project memory: the launch line and the single-dash failure.

## Evidence limits
Nothing was launched. Whether RunScript can open the 20 GB-class live place file at all, and how long it takes, are unknown.

## Next exercise
With the owner's go-ahead and a small scratch `.rbxl`, run Recipe 1 and confirm the log file appears and Studio exits.

Related: [Track P index](INDEX.md) · [30 limits audit](30%20Offline%20script%20limits%20audit.md) · [42 jest-roblox-cli](42%20jest-roblox-cli%20and%20Jest-Lua%20backends.md) · [01 preflight](01%20Studio%20MCP%20session%20preflight.md)
