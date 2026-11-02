> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# StyLua Formatter

StyLua is an opinionated code formatter for Lua and Luau, like Prettier. It ends style arguments: everyone's code looks the same and diffs stay small.

- **Config** `stylua.toml` (or `.stylua.toml`):

```toml
column_width = 120
indent_type = "Tabs"
quote_style = "AutoPreferDouble"
call_parentheses = "Always"
syntax = "Luau"
```
- **Run**: `stylua src` formats in place; `stylua --check src` fails if anything is unformatted (use in [[CI for Roblox Projects]]).
- **Editor**: VS Code "StyLua" extension, turn on format-on-save.
- **Ignore**: `-- stylua: ignore` above a statement, or `.styluaignore` for files.
- **Gotchas**:
  - Format the whole repo once in a single commit, so later diffs are clean.
  - Studio's own editor won't run StyLua; it's for [[Rojo]] projects.
  - Pin the version with [[Rokit and Aftman Toolchain Managers]]; different versions format slightly differently.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Selene Linter]] | [[Luau LSP]] | [[CI for Roblox Projects]] | [[Git Workflow for Roblox]] | [[Rokit and Aftman Toolchain Managers]]
