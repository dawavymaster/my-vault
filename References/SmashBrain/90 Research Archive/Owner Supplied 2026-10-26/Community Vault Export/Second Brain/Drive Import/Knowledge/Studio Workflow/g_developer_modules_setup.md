> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-studio-workflow
source: "Google Drive folder 'aihivemind' (brain/studio_workflow), imported 2026-10-23, scrubbed"
---
# Roblox Developer Modules Setup Pattern
Skills: [[skill_studio_workflow]] (+ [[skill_scripting_luau]])
Source: `roblox-docs/developer-modules/*`, `resources/battle-royale`, `resources/weapons-kit`
- Official modules (Emote Bar, Event Sequencer, Friends Locator, Merch Booth, Photo Booth, Profile Card, Scavenger Hunt, Selfie Mode, Social Interactions, Surface Art) all insert as a package model with PackageLink + Install script.
- Install script spreads children into ReplicatedStorage / ServerScriptService / StarterPlayer automatically on run.
- Configure with a LocalScript named Configure<Module> in StarterPlayerScripts (client) or a Script in ServerScriptService (server), calling the module's configure(...) with a table.
- Custom UI: put your own ScreenGui (Enabled off) with expected child names (Portrait, DisplayName); the module clones it.
- Scavenger Hunt tokens: BasePart or Model with a number Value child; Surface Art uses attribute SurfaceCanvasFace=Right.
- Event Sequencer scenes: folder per scene with Environment (Lighting snapshot, Terrain region), Client and Server scripts; Inline BoolValue toggles.
- Kits (weapons, battle royale) keep settings in Configuration folders/modules (MainConfiguration, RarityConfiguration) - edit data, not code.
Related: [[g_collab_drafts_packages]] · [[g_weapons_kit_config]] · [[lesson_upgrade_scripted_models]]
Used in: [[lesson_folders_vs_models]] · [[lesson_open_cloud_upload]]
Linked from: [[k_rojo_wally_project_setup]] · [[k_service_lifecycle_patterns]] · [[m_studio_plugin_building]] · [[n_tool_library_catalog_by_job]]
