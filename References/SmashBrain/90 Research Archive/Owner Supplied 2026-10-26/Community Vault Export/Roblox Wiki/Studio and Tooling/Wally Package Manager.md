> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Wally Package Manager

Wally is the community package manager for Roblox Luau, like npm or Cargo. It downloads libraries (Promise, Signal, ProfileStore, Fusion, Knit, etc.) into your [[Rojo]] project.

- **Config** `wally.toml`:

```toml
[package]
name = "me/my-game"
version = "0.1.0"
registry = "https://github.com/UpliftGames/wally-index"
realm = "shared"

[dependencies]
Promise = "evaera/promise@4.0.0"

[server-dependencies]
[dev-dependencies]
```
- **Install**: `wally install` creates `Packages/` (shared), `ServerPackages/`, `DevPackages/`. Map them in [[Rojo Project JSON]].
- **Use**: `local Promise = require(ReplicatedStorage.Packages.Promise)`.
- **Types**: run `wally-package-types` so [[Luau LSP]] sees package types through the thunk files.
- **Gotchas**:
  - Commit `wally.lock`; add `Packages/` to `.gitignore` and install in CI.
  - Server-only packages in `ServerPackages` must map to ServerScriptService/ServerStorage, not ReplicatedStorage.
  - Some newer projects use pesde as an alternative.
- Install the `wally` binary with [[Rokit and Aftman Toolchain Managers]].

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Rojo]] | [[Rojo Project JSON]] | [[Rokit and Aftman Toolchain Managers]] | [[Luau LSP]] | [[ModuleScripts]]
