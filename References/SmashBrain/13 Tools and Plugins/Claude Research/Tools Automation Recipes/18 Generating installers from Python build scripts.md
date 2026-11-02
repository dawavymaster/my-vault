---
title: "Generating installers from Python build scripts"
tags: [tools, python, installer, codegen, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Generating installers from Python build scripts

## Purpose
Hand-written installers drift: anchors go stale, manifests disagree with the module, and Lua escaping breaks. The project's `build_326s.py` and `build_327s.py` solve this by generating the installer's data block from validated inputs and failing loudly. This note records that technique so new installers start from it.

## Mechanism (from `Blender/Skins327/game/build_327s.py`, header and first 60 lines read)
- **Inputs:**
  - five Blender manifests (`<Skin>/out/manifest.json`);
  - the module source (`Skin327.module.luau`);
  - a read-only snapshot of live scripts (`Blender/_audit/src`).
- **Checks before writing:**
  - each manifest's skin and hero ids match the table in the script;
  - body colours exist for all six R6 parts;
  - unsupported fields (`hidden_bones`) are rejected;
  - piece bones belong to `{Head, Torso, Right Arm, Left Arm, Right Leg, Left Leg}`;
  - the installer's script anchors are re-counted against the snapshot.
- **A small `lua()` serializer** turns Python values into Lua literals: booleans, rounded floats, JSON-quoted strings, lists and dicts. Emitted data is always valid Lua.
- **Embedding the module** uses a long string of a fixed level (`[=====[ ... ]=====]`). The builder must check that the source doesn't contain that delimiter.
- **The generated region** sits between `-- BEGIN GENERATED` and its end marker, and carries a "do not edit by hand" warning.
- **Run with `python -I build_327s.py`.** It exits non-zero on any failed check. `-I` isolates it from user site-packages and the current directory.

## Recipe: minimal builder
```python
import json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
SNAP = HERE.parent / "_audit" / "src"
DELIM = "====="

def lua(v):
    if isinstance(v, bool): return "true" if v else "false"
    if isinstance(v, (int, float)): return repr(round(v, 4)) if isinstance(v, float) else str(v)
    if isinstance(v, str): return json.dumps(v)
    if isinstance(v, list): return "{ " + ", ".join(lua(x) for x in v) + " }"
    if isinstance(v, dict): return "{ " + ", ".join(f"{k} = {lua(x)}" for k, x in v.items()) + " }"
    raise TypeError(v)

def check_anchor(script_file, old, count):
    src = (SNAP / script_file).read_text(encoding="utf-8")
    n = src.count(old)
    assert n == count, f"{script_file}: anchor found {n}x, expected {count}"

patches = json.loads((HERE / "patches.json").read_text(encoding="utf-8"))
for p in patches:
    check_anchor(p["snapshot_file"], p["old"], p["count"])
module = (HERE / "Module.luau").read_text(encoding="utf-8")
assert f"]{DELIM}]" not in module, "module contains the long-string delimiter"
block = "local PATCHES = " + lua([{k: p[k] for k in ("id", "script", "old", "new", "count", "note")} for p in patches])
inst = (HERE / "install.luau").read_text(encoding="utf-8")
a, b = inst.index("-- BEGIN GENERATED"), inst.index("-- END GENERATED")
inst = inst[:a] + "-- BEGIN GENERATED (do not edit by hand)\n" + block + "\n" + inst[b:]
(HERE / "install.luau").write_text(inst, encoding="utf-8", newline="\n")
print("ok", len(patches), "patches")
```
`json.dumps` produces escapes such as `é` that Luau string literals accept, but keep the sources ASCII where possible. `newline="\n"` avoids CRLF anchors.

## Applying it to SMASH
- **The snapshot must be fresh.** Export current live sources (through [24 syncback](24%20Rojo%20syncback%20-%20pull%20a%20saved%20place%20into%20files%20for%20diffing.md) on an owner-saved copy, or the :8195 receiver) right before building. A stale snapshot gives a clean build that then fails the in-Studio dry run. That is safe, but wastes the owner's time.
- **Keep owner decision flags** (RELEASE_PUBLIC, IMAGES and HAIR ids) outside the generated block, so the owner can edit them.
- **Add a `selene` pass** on the generated file ([25](25%20selene%20lint%20recipe.md)). The repo already has a `selene.toml` in `Skins327/game`.

## Failure checklist
- `str.count` overlapping semantics differ slightly from the Luau plain-find loop. Both count non-overlapping matches from the left, so keep anchors that can't overlap themselves.
- Floats printed with Python's `repr`, giving long tails. Round them.
- CRLF in snapshot files makes counts disagree with Studio.
- Building from a snapshot of a different place version.
- The generated file committed without its inputs.

## Sources
- `Blender/Skins327/game/build_327s.py`: docstring and first 60 lines read 2026-10-25.
- `install_327s.luau`: the generated-block marker and the long-string embedding.

## Evidence limits
**Tested 2026-10-25 in the scratch lab** (`scratchpad/lab/builder`). The minimal builder, copied verbatim from this note:
- generated a valid `PATCHES` block from a one-patch JSON against a Combo.luau snapshot;
- passed selene with 0 errors;
- re-ran in place without problems, because the BEGIN marker is kept;
- exited 1 with `anchor found 1x, expected 2` after the count was deliberately changed.

Caveat: the checks are `assert` statements, which `python -O` strips. Run the builder without `-O`, or replace them with `if ...: sys.exit(msg)`. The project's real builders were not re-run.

## Next exercise
Run `python -I build_327s.py` in a dry context and confirm a zero exit with the current snapshot. Then deliberately change one anchor in a copy to confirm a non-zero exit with a clear message.

Related: [Track P index](INDEX.md) · [17 installer](17%20Installer%20pattern%20anatomy%20-%20DRY_RUN%20anchors%20backups.md) · [19 anchors](19%20Anchor%20design%20for%20source%20patches.md) · [49 manifests](49%20Manifests%20and%20truth%20files%20from%20Blender.md)
