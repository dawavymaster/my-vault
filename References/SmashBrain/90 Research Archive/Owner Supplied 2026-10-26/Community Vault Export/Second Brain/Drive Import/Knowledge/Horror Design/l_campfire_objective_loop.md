> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-horror-design
source: "Google Drive folder 'aihivemind' (brain/horror_design), imported 2026-10-23, scrubbed"
---
# Campfire Gather-and-Light Objective (campingsite)
Skills: [[skill_horror_design]] (+ [[skill_game_design]], [[skill_lighting_atmosphere]], [[skill_hud_design]])
Source: `matyasjay/campingsite` src/Scripts/Items/Pit.server.luau, Tools/AxeTool.server.luau, Toolkits/Observer.luau, Restart.client.luau, Lighting.server.luau
- Core loop: chop trees with Axe -> logs drop -> carry one at a time -> touch fire pit; find Stone (Pick) and Flint; when all met, enable `Fire` and show win frame.
- Requirements as a table `{logs={current,required}, stone={...}, flint={...}}`; one helper builds the sign/HUD text: "We need logs and flint" or the done message. Reuse for any multi-item task.
- `required` logs = number of hidden log parts in the pit model (`#Woods:GetChildren()`). Each delivery sets the next log `Transparency = 0`: progress is visible in the world, not only UI.
- Tree config in attributes: `Trunk:GetAttribute("numOfChops")`; swing only counts if `(root - trunk).Magnitude < 5`. Log spawns at a `LogSpawn` part on the tree.
- Carry state as player bools (HasLog, HasStone, HasFlint): one item per hand = more trips through the dark forest.
- Touch debounce 2 s on pit and pickup; track lifetime stats (swings, logs) for a stats GUI.
- Reset: zero pit attributes, hide logs, disable fire, then step `Lighting.TimeOfDay` back hour by hour (5 x 1 s) for a visible dusk transition.
- Lighting used: Ambient 0,0,0, Brightness 2.75, ShadowSoftness 1, EnvDiffuse 0.9 / Specular 0.5, plus Atmosphere, Bloom, DOF, SunRays.
- HSP idea: "keep the camp fire alive" = safe zone light; fuel runs down, players must leave light to fetch logs; creature cannot enter fire radius.
- Gotchas: tools use `Touched` on spawned logs; logic is client-trusting (bools on player). In HSP validate pickups on server with distance checks.
Related: [[l_datastore_save_gotchas]] · [[l_round_state_machine_patterns]] · hsp_forest (not imported) · [[horror_lighting_moods]] · [[survival_forest_scenes]]
