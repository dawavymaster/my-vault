---
title: "Anchor design for source patches"
tags: [tools, scripts, patches, anchors, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Anchor design for source patches

## Purpose
An anchor is the exact text an installer finds and replaces. Good anchors make patches safe: they match exactly once, survive unrelated edits, and fail loudly when the code has moved. Bad anchors either silently match the wrong place or break on whitespace.

## Rules
1. **Unique by count, not by hope.** Every anchor has an expected count, usually 1, and the installer checks it ([17](17%20Installer%20pattern%20anatomy%20-%20DRY_RUN%20anchors%20backups.md)).
2. **Plain text matching only.** Use `string.find(s, old, i, true)` in Luau and `str.count` in Python. Never `gsub` with a pattern. Characters such as `( ) . % + - * ? [ ^ $` are magic in Luau patterns. The vault records a gsub on a marker containing `(` that failed **silently**.
3. **Prefer a whole meaningful line or statement**, for example `local KNOCKDOWN_GUARD = 0.6`, over a fragment like `0.6` that appears 40 times.
4. **Include a stable neighbour when the line itself repeats.** Two lines (with `\n` inside the anchor) are fine. Five lines are fragile.
5. **Avoid anchoring on comments that people edit**, or on formatting that StyLua might change. If the codebase gets formatted, re-snapshot before building.
6. **Line endings.** Studio sources can contain `\r\n`. Normalise the snapshot to compare, but build anchors from the **real** source bytes, or have the applier report CR presence (the patch-set applier prints a CR hint on failed counts).
7. **Insertions use an anchor plus append**: `old = "end -- Config.ForHero"`, `new = "<new block>\nend -- Config.ForHero"`. Never "insert at line N".
8. **Idempotency marker.** Every inserted block carries a tag comment such as `-- [P:retime-327s]`. The installer checks that the marker is absent before inserting, and treats "present, unchanged" as already applied.
9. **Order within a script matters.** Patches apply in list order on the evolving text. A later anchor must not include text an earlier patch changed.

## Recipe: an anchor finder (Python, against a snapshot)
```python
import sys, pathlib
src = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
needle = sys.argv[2]
hits = []
i = src.find(needle)
while i != -1:
    line = src.count("\n", 0, i) + 1
    hits.append(line)
    i = src.find(needle, i + len(needle))
print(f"{len(hits)} hit(s) at lines {hits}; CR present: {chr(13) in src}")
```
Run it with `python -I anchor_find.py snapshot/UltimateClient101.luau "V132={Hero="` and widen the needle until it reports exactly one hit.

## Applying it to SMASH
- **UltimateClient101:** the V132 priority table overrides per-hero variables, so anchor on the V132 entry, not the director variable, or the patch "works" but has no effect (memory).
- **Hero timing** belongs in the retime override block before `function Config.ForHero`. Anchor on that function line and insert above it. The memory says edits inside the nested Superman profile are fragile.
- **The 326s/327s pattern:** "each anchor stays unique after the 326s patch". When two installers touch the same script, check anchor uniqueness against the snapshot **after** the first installer's changes.

## Failure checklist
- An anchor copied from the IDE with tabs turned into spaces.
- An anchor that includes a version-stamped number that changes each release.
- Two patches whose anchors overlap.
- A missing idempotency marker, so the second run inserts twice.
- Trusting a Python count when the Studio source has CRLF and the snapshot doesn't.

## Sources
- `Blender/_audit/gameplay/apply_patchset.luau` (local): plain-find counting, CR hint, "already present, unchanged".
- `install_327s.luau` header: the claim that anchors stay unique after 326s.
- Project memory: the V132 override and the silent gsub failure.
- [Luau string library: patterns](https://luau.org/library#string-library): pattern magic characters (from general knowledge, not re-read in this session).

## Evidence limits
These rules are drawn from local practice. The anchor-finder snippet is untested. Run it once on a fixture before relying on it.

## Next exercise
Run the finder on three anchors from the most recent installer against today's snapshot and record their hit counts.

Related: [Track P index](INDEX.md) · [17 installer](17%20Installer%20pattern%20anatomy%20-%20DRY_RUN%20anchors%20backups.md) · [06 script edits](06%20Script%20edits%20-%20multi_edit%20versus%20exact%20Source%20replacement.md) · [18 builder](18%20Generating%20installers%20from%20Python%20build%20scripts.md)
