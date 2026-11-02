> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-scripting-luau
source: "Google Drive folder 'aihivemind' (brain/scripting_luau), imported 2026-10-23, scrubbed"
---
# Core Tutorial Scripting Patterns
Skills: [[skill_scripting_luau]] (+ [[skill_roblox_api]] [[skill_studio_workflow]])
Source: `roblox-docs/tutorials/script-game-behavior`, `roblox-docs/tutorials/creating-a-health-pickup`, `roblox-docs/tutorials/record-and-display-player-data`, `roblox-docs/tutorials/intro-to-scripting`, `roblox-docs/tutorials/deadly-lava`, `roblox-docs/tutorials/fading-trap`
- Coins/pickups: put copies in a Folder; one server Script loops for _, item in ipairs(folder:GetChildren()) and connects Touched.
- One script per system (CoinService), not one per part.
- Pickup: hide + cooldown then restore (Transparency/CanTouch), PointLight child for glow.
- Hazard: Part with Kill script setting Humanoid.Health = 0 on touch; disappearing platform fades Transparency in a for loop.
- for count = 1, 10, 1 do: control var, end, step.
- Player data: ModuleScripts PlayerData + Leaderboard in ServerStorage, required by server scripts.
- RemoteFunction in ReplicatedStorage for upgrade/purchase buttons; server decides.
- Anchor static parts (Anchored = true) or they fall at Play.
- Keep remote event folders in ReplicatedStorage; Events read via ReplicatedStorage.Events.
Related: [[f_rounds_teams_loop]] · [[f_constraints_doors_elevators]] · [[lesson_group_scripted_models]]
Used in: hsp_config (not imported) · [[lesson_folders_vs_models]] · [[lesson_upgrade_scripted_models]]
Linked from: [[i_procedural_models]] · [[j_luau_language_gotchas]] · [[j_remote_events_delivery_rules]] · [[k_library_picker_map]] · [[k_networking_libs_lessons]] · [[k_profilestore_player_data]] · [[k_service_lifecycle_patterns]] · [[l_datastore_save_gotchas]] · [[m_datastore2_backups_utils]] · [[m_emergency_light_patterns]]
