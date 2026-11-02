> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# CI for Roblox Projects

Continuous integration runs your checks on every push: format, lint, type check, build, test, and optionally deploy. GitHub Actions is the usual choice for [[Rojo]] projects.

- **Typical pipeline**:
  1. Install tools with Rokit (a setup action such as `CompeyDev/setup-rokit`), see [[Rokit and Aftman Toolchain Managers]].
  2. `wally install` ([[Wally Package Manager]]).
  3. `stylua --check src` ([[StyLua Formatter]]).
  4. `selene src` ([[Selene Linter]]).
  5. `rojo sourcemap` + `luau-lsp analyze` ([[Luau LSP]]).
  6. `rojo build -o game.rbxl`.
  7. Run tests via [[Open Cloud Luau Execution]] on a test place.
  8. On `main`: [[Open Cloud Place Publishing]] to staging; production on a tag.
- **Secrets**: store the API key as `ROBLOX_API_KEY` in repo secrets; never echo it.
- **Gotchas**:
  - Steps 3-5 are fast and catch most mistakes; start there.
  - Use a separate test experience so CI doesn't touch real player data.
  - Rate limits on GitHub tool downloads: pass `GITHUB_TOKEN` to the setup action.
- The roblox-dev setup skill can scaffold this layout.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Git Workflow for Roblox]] | [[Open Cloud Place Publishing]] | [[Open Cloud Luau Execution]] | [[TestEZ]] | [[Jest-Lua]]
