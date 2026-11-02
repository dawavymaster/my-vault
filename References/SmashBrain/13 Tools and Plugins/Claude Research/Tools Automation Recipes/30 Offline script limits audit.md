---
title: "Offline script limits audit"
tags: [tools, python, audit, luau, limits, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Offline script limits audit

## Purpose
SMASH has two hard practical limits recorded in the vault:
- about 195k characters per script;
- 200 locals per function. Luau's register limit means a function can't have more than 200 local variables alive at once.

Hitting either one breaks a script at the worst moment, usually when an installer adds a block. This audit finds scripts close to either limit **offline**, from a snapshot folder.

## Mechanism
A small Python tokenizer:
- skips comments and strings, including long brackets `[==[ ]==]` and backtick strings;
- tracks block structure: `function`, `do`, `then`, `repeat`, `while`, `for`, `elseif`, `end`, `until`;
- counts locals declared in each block, including `local a, b, c` and `local function`;
- reports the **maximum number of locals alive at once** inside any function, where the top-level chunk counts as a function. A block's locals stop counting when the block ends, which matches how Luau frees registers.

It is a heuristic early warning, not a compiler. Function parameters and for-loop variables aren't counted, so the real number can be a little **higher**. Hence the default warning threshold of 180, not 200.

## The script (tested)
The full file, with its self-check, is saved at `RobloxGames/Tools/Automation/limits_audit.py`. Its core is below.
```python
import re, sys
from pathlib import Path
TOKEN = re.compile(r"--\[(=*)\[.*?\]\1\]|--[^\n]*|\[(=*)\[.*?\]\2\]|\"(?:\\.|[^\"\\\n])*\"|'(?:\\.|[^'\\\n])*'|`(?:\\.|[^`\\])*`|[A-Za-z_]\w*|\S", re.S)

def audit(src):
    toks = [m.group(0) for m in TOKEN.finditer(src) if not m.group(0).startswith("--")]
    stack, best, skip_then, skip_do = [ ["chunk", 0] ], 0, False, False
    for i, t in enumerate(toks):
        if t == "local":
            n = 1
            if i + 1 < len(toks) and toks[i + 1] != "function":
                j = i + 2
                while j < len(toks) and toks[j] == ",": n += 1; j += 2
            stack[-1][1] += n
            live = 0
            for e in reversed(stack):
                live += e[1]
                if e[0] in ("chunk", "f"): break
            best = max(best, live)
        elif t == "function": stack.append(["f", 0])
        elif t == "elseif": skip_then = True
        elif t in ("while", "for"): stack.append(["b", 0]); skip_do = True
        elif t in ("do", "then", "repeat"):
            if t == "then" and skip_then: skip_then = False
            elif t == "do" and skip_do: skip_do = False
            else: stack.append(["b", 0])
        elif t in ("end", "until") and len(stack) > 1: stack.pop()
    return best
```
Usage: `python -I limits_audit.py <snapshot folder> [--chars 195000] [--locals 180]`. It exits 1 when anything is flagged.

## Test results (2026-10-25)
- **Self-check passed:**
  - simple and multi-name locals;
  - `local function`;
  - locals inside strings and comments ignored;
  - 190 locals in one function counted as 190;
  - an if/elseif block shares one scope;
  - 300 `do local x end` blocks count as 1 alive at once.
- **Run on the 2026-10-24 snapshot** (`Blender/_audit/src`, 1167 files) at the default thresholds:
  - **2 files flagged:** `ReplicatedStorage.SpiderCombat.Cues135D` (186 locals alive at once) and `StarterPlayerScripts.UniverseMenu` (187);
  - no file over 195,000 characters.

  At threshold 150, 12 files flagged, including DuelClient158 (168), EntranceChoreography132 (172) and KratosChoreography125 (162).

## Applying it to SMASH
- **Cues135D and UniverseMenu are within about 13 locals of the limit by this heuristic.** Any installer adding locals at their top level should instead put new state into a table, for example `local S = {}`, then `S.newThing = ...`. Or it should wrap new code in a `do ... end` block. Record this in `99 Vault Administration/History/Open issues.md` as a watch item.
- Run the audit on every fresh snapshot and on the **patched** source an installer is about to write. Add it to the builder ([18](18%20Generating%20installers%20from%20Python%20build%20scripts.md)).

## Failure checklist
- Trusting the count as exact. It ignores parameters and loop variables.
- Running it on a stale snapshot.
- Hiding warnings by raising the threshold.
- Fixing by mass refactor outside an installer.

## Sources
- The script was written and tested in this session. Results are listed above.
- Vault limits: project memory ("≤200 locals per function, ≤~195k chars per script").
- The Luau register limit of 200 locals per function is general knowledge of the Luau compiler, not re-read today.

## Evidence limits
A heuristic tokenizer: string interpolation edge cases and unusual syntax (generic type syntax using `<>`) aren't specially handled. The flagged scripts compile today, so the counts are near the limit, not over it.

## Next exercise
Run the real Luau compiler (a Studio `loadstring` of the patched source in the installer dry run) on Cues135D with ten extra top-level locals added, to find the true margin and calibrate the heuristic.

Related: [Track P index](INDEX.md) · [24 syncback](24%20Rojo%20syncback%20-%20pull%20a%20saved%20place%20into%20files%20for%20diffing.md) · [18 builder](18%20Generating%20installers%20from%20Python%20build%20scripts.md) · [04 probes](04%20execute_luau%20read-only%20probe%20library.md)
