> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-studio-workflow
source: "Google Drive folder 'aihivemind' (brain/studio_workflow), imported 2026-10-23, scrubbed"
---
# Rojo + Wally Project Setup
Skills: [[skill_studio_workflow]] (+ [[skill_scripting_luau]])
Source: `rojo-rbx/rojo/README.md, CHANGELOG.md; Roblox/place-ci-cd-demo/default.project.json, foreman.toml; dphfox/Fusion/wally.toml; Sleitnick/Knit/default.project.json`
- Rojo syncs files <-> Studio so you use VS Code + Git. `rojo serve` + Studio plugin; `rojo build -o game.rbxl`; `rojo upload` to publish.
- File rules: `x.server.luau` = Script, `x.client.luau` = LocalScript, `x.luau` = ModuleScript, folder with `init.luau` = module with children. `.meta.json` sets extra properties.
- default.project.json tree: ReplicatedStorage.Shared <- src/shared, ServerScriptService.Server <- src/server, StarterPlayer.StarterPlayerScripts.Client <- src/client.
- Can also set properties in project file (`$properties` on Lighting, Workspace, a Baseplate Part with `$className`).
- Wally: `wally.toml` [dependencies] like `Fusion = "elttob/fusion@0.3.0"`; `wally install` makes Packages/ (shared) and ServerPackages/ (server realm). Map `Packages` -> ReplicatedStorage.Packages, ServerPackages -> ServerScriptService.
- Pin tools with aftman/foreman/rokit toml (rojo, selene, stylua, wally) so everyone uses same versions.
- `emitLegacyScripts=false` makes Scripts with RunContext instead of LocalScript (newer style).
- `rojo syncback` (7.x) pulls a place file back into a project; Studio plugin has optional two-way sync for some edits.
- `rojo sourcemap` is needed by luau-lsp for require types.
- Gotcha: "partially managed" (only scripts in Rojo, map built in Studio) is the safe choice for builder-heavy games like HSP.
Related: [[k_ci_cd_open_cloud_tests]] · [[k_library_picker_map]] · [[g_developer_modules_setup]] · [[g_collab_drafts_packages]]
