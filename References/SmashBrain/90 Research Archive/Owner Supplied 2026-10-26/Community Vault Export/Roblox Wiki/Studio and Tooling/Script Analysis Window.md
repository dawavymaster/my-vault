> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Script Analysis Window

Script Analysis (View tab > Script Analysis) lists every Luau warning and error across all scripts in the place, without running the game.

- **What it catches**: syntax errors, unknown globals, unused variables, shadowed locals, type errors (in `--!strict` or `--!nonstrict`), deprecated API use.
- **Click a row** to jump to the line in the [[Script Editor Features|script editor]].
- **Type modes**: put `--!strict` at the top of a script for full checking, `--!nocheck` to silence it. See [[Luau Type Checking]].
- **Lint comments**: `--!nolint UnknownGlobal` disables a lint rule for a file.
- **Gotchas**:
  - It only knows the code in the place. Runtime problems (nil instances, timing) need the [[Output Window]] and the debugger.
  - Huge numbers of warnings hide real ones; fix or silence noisy ones.
  - Rojo users get the same checks earlier from [[Luau LSP]] and [[Selene Linter]] in CI.
- Run it before every publish; a zero-error list is a cheap quality bar.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Script Editor Features]] | [[Output Window]] | [[Selene Linter]] | [[Luau LSP]] | [[Luau Type Checking]]
