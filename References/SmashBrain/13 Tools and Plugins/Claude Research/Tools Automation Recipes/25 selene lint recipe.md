---
title: "selene lint recipe"
tags: [tools, selene, lint, luau, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# selene lint recipe

## Purpose
Catch real bugs in generated installers, new modules and snapshot code before they reach Studio: unused variables, shadowing, undefined globals, wrong standard-library use and suspicious control flow. Do it cheaply, offline, and with exit codes CI can use.

## Mechanism
selene reads `selene.toml` from the directory it runs in.
- `std = "roblox"` loads Roblox globals (game, workspace, Enum, task and others) and Roblox-specific lints.
- Libraries chain with `+`, for example `std = "roblox+smash"`, where `smash.yml` declares project globals.
- The `[lints]` table sets each lint to allow, warn or deny.
- `[config]` tunes individual lints.
- `exclude = ["vendor/*", "*.spec.luau"]` skips files.

## Tested behaviour (2026-10-25, selene 0.32.0, scratch fixture)
- `selene.toml` containing only `std = "roblox"` worked straight away. There was no "game is not defined" error and no separately generated roblox yml was needed.
- An unused `local unused = 5` produced `warning[unused_variable]` with a code frame. The summary read 0 errors, 1 warning, 0 parse errors, and **the exit code was 1**, so warnings fail CI by default.
- A generated installer block also linted with 0 errors ([18](18%20Generating%20installers%20from%20Python%20build%20scripts.md)).

## Recipe
```toml
# selene.toml
std = "roblox"
exclude = ["snap/ServerStorage/UltimateBackups/*"]

[lints]
unused_variable = "warn"
shadowing = "warn"
global_usage = "deny"        # SMASH rule: ModuleScripts, not _G
multiple_statements = "allow"
```
```powershell
selene src                         # human output
selene --display-style=quiet src   # one line per finding, for logs
```
Inline suppression for a deliberate case: `-- selene: allow(unused_variable)` on the line above.

## Baseline run on the live-code snapshot (2026-10-25)
selene 0.32.0 with `std = "roblox"` over `Blender/_audit/src`, which is 1167 files exported on 2026-10-24. It took under 5 minutes and reported **60 errors, 117,704 warnings, 0 parse errors**.
- **Warnings are dominated by style:**
  - multiple_statements: 108,457, because the code is written densely with many statements per line;
  - unused_variable: 3,090;
  - shadowing: 2,703;
  - global_usage: 2,234;
  - deprecated: 593.
- **Many "errors" are std false positives.** Examples:
  - `CFrame.identity:Lerp`;
  - `Vector3.xAxis:Cross`;
  - one-argument `assert`;
  - two-argument `vector.create`.

  The bundled std models constants and newer Luau signatures imperfectly. Tune with `[lints] incorrect_standard_library_use = "warn"` or a custom std.
- **`undefined_variable` (8 hits) is the high-value lint. It found what looks like a real bug:**
  - `ServerScriptService.SpiderCombat`, about line 1865: `local wall=workspace:Raycast(...)` was written **after** a `--` comment on the same line. So the declaration is commented out, `wall` is an undefined global (nil), and the claw-flight loop never stops at walls or uses the hit position.
  - Other hits to inspect:
    - `stepL=L` in ArmanChoreography132:1828 (L undefined, so it is nil);
    - `dark` in ATrainSet163:740;
    - `SKID` in ATrainFX163:1435;
    - `active` in GothamClient175:306.
  - These come from the 2026-10-24 snapshot and may have been fixed since. They were filed in `99 Vault Administration/History/Open issues.md` for owner-approved verification. Nothing was changed.

## Applying it to SMASH
- **Run it on every generated installer.** The repo already keeps a `selene.toml` in `Blender/Skins327/game/`.
- **Run it on the syncback snapshot** to find dead variables and globals in the live code. Report the findings, don't auto-fix: live scripts change only through installers.
- **A gate for new pure modules** (combo math, damage tables) together with unit tests.
- Start the baseline in `warn` mode. A first run over 1100+ legacy scripts will be noisy. Record the counts as a baseline and fail only on **new** findings, by diffing against it.

## Failure checklist
- Running from the wrong directory, so selene picks up no config and uses the Lua 5.1 std.
- Treating exit 1 as "broken". It may be warnings only, so read the summary line.
- Mass-fixing lint in live scripts outside an installer.
- `global_usage = "deny"` on legacy code with no baseline, which floods the output.

## Sources
- [selene configuration](https://kampfkarren.github.io/selene/usage/configuration.html) and [Roblox guide](https://kampfkarren.github.io/selene/roblox.html): raw markdown from the repo docs, read 2026-10-25.
- Local test runs in the scratch lab (selene 0.32.0).

## Evidence limits
`--display-style=quiet` and the inline-allow syntax come from general knowledge of selene and weren't re-tested today. Run `selene --help` to confirm. Behaviour across the full SMASH snapshot is unmeasured.

## Next exercise
Check the SpiderCombat `wall` finding against the live source with a read-only `script_read`. Then make `undefined_variable = "deny"` the one hard CI gate, and keep the style lints as warnings diffed against the baseline.

Related: [Track P index](INDEX.md) · [26 StyLua](26%20StyLua%20format%20recipe.md) · [40 CI](40%20GitHub%20Actions%20lint%20and%20format%20workflow.md) · [F38 Luau review checklist](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/38%20Luau%20code%20review%20checklist.md)
