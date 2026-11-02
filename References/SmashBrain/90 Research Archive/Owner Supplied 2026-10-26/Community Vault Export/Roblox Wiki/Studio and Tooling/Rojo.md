> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Rojo

Rojo is the open-source tool that syncs Luau files on disk into Roblox Studio, so you can write code in VS Code, use Git, and run linters and CI. It is the standard for professional Roblox teams.

- **Parts**: a CLI (`rojo`) and a Studio plugin. The CLI serves your project; the plugin connects and applies changes live.
- **Commands**:
  - `rojo init` - new project.
  - `rojo serve` - start live sync (default port 34872), then click Connect in the plugin.
  - `rojo build -o game.rbxl` - build a place file from disk (for CI and [[Open Cloud Place Publishing]]).
  - `rojo sourcemap --watch -o sourcemap.json` - for [[Luau LSP]].
- **File rules**: `x.server.luau` = Script, `x.client.luau` = LocalScript, `x.luau` = ModuleScript, `init.luau` turns a folder into that script.
- **Config**: `default.project.json`, see [[Rojo Project JSON]].
- **Gotchas**:
  - Sync is one-way by default (disk to Studio). Edits made in Studio scripts get overwritten.
  - Only mapped folders are managed; the map can stay in Studio ("partially managed" setup).
  - Two people syncing into one [[Team Create]] place will fight.
- Install via [[Rokit and Aftman Toolchain Managers]].

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Rojo Project JSON]] | [[Wally Package Manager]] | [[Git Workflow for Roblox]] | [[Luau LSP]] | [[ModuleScripts]]
