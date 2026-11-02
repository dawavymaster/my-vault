> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Git Workflow for Roblox

Roblox places are binary blobs, so real version control means keeping code (and some assets) as files with [[Rojo]] and committing those to Git.

- **What goes in Git**: `src/`, `default.project.json`, `wally.toml`, `wally.lock`, `rokit.toml`, `selene.toml`, `stylua.toml`, `.luaurc`, tests.
- **What stays out** (`.gitignore`): `Packages/`, `ServerPackages/`, `DevPackages/`, `sourcemap.json`, built `*.rbxl`, `*.rbxl.lock`.
- **The map**: usually stays in Studio ([[Team Create]] + [[Version History]]). Some teams export models as `.rbxm`/`.rbxmx` into the repo, but merges of binary files don't work.
- **Branching**: feature branches + pull requests; CI runs lint, format check, type check and tests (see [[CI for Roblox Projects]]).
- **Deploy**: merge to `main` triggers `rojo build` + [[Open Cloud Place Publishing]] to a test place; a tag or manual step publishes to production.
- **Gotchas**:
  - Studio-side script edits are lost on the next sync; enforce "code only in the repo".
  - Keep a separate dev place so branches don't stomp the live game.
  - Never commit Open Cloud API keys; use CI secrets.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Rojo]] | [[CI for Roblox Projects]] | [[Version History]] | [[Open Cloud API Keys]] | [[StyLua Formatter]]
