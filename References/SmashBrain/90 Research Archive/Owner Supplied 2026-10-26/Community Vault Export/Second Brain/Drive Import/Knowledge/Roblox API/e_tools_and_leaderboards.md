> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-roblox-api
source: "Google Drive folder 'aihivemind' (brain/roblox_api), imported 2026-10-23, scrubbed"
---
# Tools and Leaderstats Leaderboards
Skills: [[skill_roblox_api]] (+ [[skill_combat]], [[skill_progression_economy]])
Source: `roblox-docs/players/in-experience-tools`, `roblox-docs/players/leaderboard`
- Tool = Tool instance with a part named `Handle`; character's RightHand grip welds to Handle. Put tools in StarterPack or player Backpack; they show in hotbar inventory.
- Fix wrong hold angle with `Tool.Grip` (or GripPos/GripForward/GripUp) instead of rotating the mesh.
- Extra parts weld to Handle; physics parts can hang via RopeConstraint (lantern on a stick).
- `RequiresHandle=false` for abilities without a model; `Activated` fires on click, `Equipped/Unequipped` for setup.
- Player list leaderboard: server Script in ServerScriptService, on PlayerAdded create Folder `leaderstats` under player, add IntValue named `Gold` (stat name shown as column).
- Multiple stats = multiple values; first one sorts the list. Values update live.
- Persistent/global leaderboards: OrderedDataStore + SurfaceGui board (Creator Hub template), with friends/global tabs.
- Teleport access control (Creator Hub): limit teleports to places in same universe for security.
- HSP: leaderstats like "Nights Survived", flashlight as Tool with Handle + SpotLight.
Related: [[e_text_chat_bubbles_commands]] · [[e_assemblies_constraints_collisions]] · hsp_config (not imported)
