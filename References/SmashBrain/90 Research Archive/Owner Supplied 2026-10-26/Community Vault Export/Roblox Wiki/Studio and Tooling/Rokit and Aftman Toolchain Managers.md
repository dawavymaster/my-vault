> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Rokit and Aftman Toolchain Managers

Toolchain managers pin exact versions of CLI tools (rojo, wally, selene, stylua, luau-lsp) per project so every teammate and CI runs the same versions.

- **Rokit** (current choice, by filiptibell): `rokit.toml` in the repo.

```toml
[tools]
rojo = "rojo-rbx/rojo@7.4.4"
wally = "UpliftGames/wally@0.3.2"
selene = "Kampfkarren/selene@0.27.1"
stylua = "JohnnyMorganz/StyLua@2.0.2"
```
  - `rokit add rojo-rbx/rojo` adds a tool; `rokit install` installs everything listed.
- **Aftman** (older, `aftman.toml`) and **Foreman** (`foreman.toml`) work the same way; Rokit can read their files.
- **How it works**: tools are downloaded from GitHub releases and exposed as shims on your PATH; running `rojo` picks the version from the nearest config file.
- **Gotchas**:
  - Versions above are examples; pin what you actually tested.
  - GitHub rate limits can break installs in CI; set a token.
  - Restart your terminal after first install so the PATH change applies.
- Used by [[CI for Roblox Projects]] through a setup action.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Rojo]] | [[Wally Package Manager]] | [[Selene Linter]] | [[StyLua Formatter]] | [[CI for Roblox Projects]]
