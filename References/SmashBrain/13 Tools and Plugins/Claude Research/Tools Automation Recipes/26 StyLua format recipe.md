---
title: "StyLua format recipe"
tags: [tools, stylua, format, luau, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# StyLua format recipe

## Purpose
Format new Luau files consistently, and check formatting in CI, without causing huge noisy diffs in SMASH's live legacy scripts or breaking installer anchors.

## Mechanism
StyLua is a deterministic formatter.
- **Config:** it looks for `stylua.toml` or `.stylua.toml` from the file's folder up to the folder it was run in. Failing that, it uses `.editorconfig`, then its defaults.
- **Options:**
  - `syntax`: set `Luau` to avoid the Lua 5.2 `::label::` versus Luau `::` type-assertion clash;
  - `column_width`: 120;
  - `line_endings`: Unix or Windows;
  - `indent_type`: Tabs;
  - `indent_width`: 4;
  - `quote_style`;
  - `call_parentheses`;
  - `collapse_simple_statement`;
  - `block_newline_gaps`;
  - `space_after_function_names`.
- **Modes:**
  - `--check` prints a diff and exits non-zero without writing;
  - `--verify` re-parses the output and compares it with the input before saving, which is useful when adopting StyLua on a big codebase;
  - `--respect-ignores` makes directly passed files obey `.styluaignore`.
- **Skips:** `-- stylua: ignore` on the next statement, or `-- stylua: ignore start` and `-- stylua: ignore end` for a block.
- **Optional:** requires-sorting can also sort `game:GetService` lines.

## Tested behaviour (2026-10-25, StyLua 2.5.2)
On the fixture, `stylua --check src` printed a diff that expanded `if since > WINDOW then return 1 end` into a three-line block, and **exited 1**. Nothing was written.

## Recipe
```toml
# .stylua.toml
syntax = "Luau"
column_width = 120
line_endings = "Unix"
indent_type = "Tabs"
indent_width = 4
quote_style = "AutoPreferDouble"
call_parentheses = "Always"
```
```text
# .styluaignore
snap/
Blender/_audit/
```
```powershell
stylua --check src            # CI gate
stylua --verify src           # first adoption on a folder: format with safety re-parse
```

## Applying it to SMASH
- **Format only new files and generated installers.** Don't reformat live legacy scripts:
  - every reformat changes text the installers anchor on ([19](19%20Anchor%20design%20for%20source%20patches.md));
  - it would produce a vast diff the owner can't review.
- **Installers:** format the generated file after the builder runs, then lint it. Keep the generated data block wrapped in `-- stylua: ignore start` and `-- stylua: ignore end`, so long tables stay one per line and diffs stay readable.
- **Before bumping StyLua from 2.5.2 to 2.6.0,** run both versions with `--check` on a fixture folder and review the difference (track C note 40).

## Failure checklist
- No `syntax = "Luau"`, so type assertions are misparsed.
- CRLF/LF churn from a `line_endings` mismatch.
- Running `stylua .` at the repo root and reformatting snapshots.
- Formatting a script's live source and then using an old anchor.
- Version drift between CI and local. Pin it ([22](22%20Rokit%20toolchain%20pinning%20recipe.md)).

## Sources
- [StyLua README](https://github.com/JohnnyMorganz/StyLua): raw read 2026-10-25, covering configuration discovery, the options table, `--check`, `--verify`, ignore comments, `.styluaignore` and the GitHub Action mention.
- Local test in the scratch lab.

## Evidence limits
`--verify` wasn't run. The 2.5.2 versus 2.6.0 difference wasn't measured.

## Next exercise
Run `stylua --check` with the proposed config on a generated installer. Then add the ignore block around the data and confirm only the surrounding code is reformatted.

Related: [Track P index](INDEX.md) · [25 selene](25%20selene%20lint%20recipe.md) · [40 CI](40%20GitHub%20Actions%20lint%20and%20format%20workflow.md) · [C40](../Tools%20Plugins%20Integrations/40%20Toolchain%20version%20refresh%20-%20Lune%20StyLua%20selene%20luau-lsp%20Rokit.md)
