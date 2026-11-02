---
title: "luau-lsp and rojo sourcemap for type checking"
tags: [tools, luau-lsp, types, rojo, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# luau-lsp and rojo sourcemap for type checking

## Purpose
Get real Luau type errors (wrong argument types, nil access, misspelled members) on file-based code before it reaches Studio. A Rojo sourcemap tells the type checker which file is which instance, so `require(ReplicatedStorage.Shared.Combo)` resolves.

## Mechanism
- **`rojo sourcemap <project> -o sourcemap.json`** writes a tree of `{name, className, filePaths, children}`. Tested 2026-10-25: the fixture map correctly listed `ReplicatedStorage.Shared.Combo` (ModuleScript, `src/shared/Combo.luau`) and `ServerScriptService.Server.Main` (Script).
- **luau-lsp** (1.70.1 upstream) is a language server: it gives the editor hover info, diagnostics and autocompletion. It reads the sourcemap and Roblox type definitions. It also has a command-line `analyze` mode for CI.
- **Rojo 7.7.1 fixed** `rojo sourcemap --absolute` emitting Windows verbatim `\\?\` paths, which had broken require types in luau-lsp. Use 7.7.1 or later on this PC.
- **The Roblox API dump** from Studio's CLI (`--apiV2`, see [15](15%20Studio%20command%20line%20-%20RunScript%20smoke%20tests%20and%20API%20dump.md)) is another source of current definitions.

## Recipe
```powershell
rojo sourcemap default.project.json -o sourcemap.json
# In VS Code: install the Luau Language Server extension (owner approval), enable "Rojo sourcemap" in settings.
# CI-style analysis (after an approved luau-lsp install):
luau-lsp analyze --sourcemap=sourcemap.json --definitions=globalTypes.d.luau src
```
Put `--!strict` at the top of new modules to get full checking. Track C and the roblox-dev `luau-strict-typing` skill cover the typing patterns.

## Applying it to SMASH
- **New pure modules** in a Rojo pilot ([23](23%20Rojo%20build%20and%20serve%20for%20a%20partially%20managed%20SMASH.md)) get `--!strict` plus luau-lsp in CI.
- **Legacy live scripts:** analysis of the syncback snapshot can be run as a one-off report. Expect many findings. Never mass-fix outside installers.
- **Typed remotes** are where types pay off most, because combat remotes are the main exploit surface (track K security notes).

## Failure checklist
- A stale sourcemap after files move. Regenerate it in CI before analysing.
- Windows verbatim paths with old Rojo.
- Mixing `.lua` and `.luau` naming inconsistently.
- Treating "no type errors" as "correct behaviour".
- Installing editor extensions without approval.

## Sources
- Local test: `rojo sourcemap` on the scratch fixture, 2026-10-25.
- [Rojo CHANGELOG 7.7.1](https://github.com/rojo-rbx/rojo/blob/master/CHANGELOG.md): the sourcemap path fixes.
- luau-lsp latest release tag 1.70.1 (release redirect, 2026-10-25).

## Evidence limits
luau-lsp isn't installed. The `analyze` flags shown are from general knowledge of the tool and weren't checked against its current README. Confirm them with `luau-lsp analyze --help` after installing.

## Next exercise
After an approved install, analyse the lab fixture with `--!strict` added to Combo.luau. Introduce a deliberate type error (pass a string to `Combo.next`) and confirm it's reported.

Related: [Track P index](INDEX.md) · [23 Rojo](23%20Rojo%20build%20and%20serve%20for%20a%20partially%20managed%20SMASH.md) · [25 selene](25%20selene%20lint%20recipe.md) · [40 CI](40%20GitHub%20Actions%20lint%20and%20format%20workflow.md)
