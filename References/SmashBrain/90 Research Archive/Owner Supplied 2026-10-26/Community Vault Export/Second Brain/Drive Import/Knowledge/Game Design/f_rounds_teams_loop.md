> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-game-design
source: "Google Drive folder 'aihivemind' (brain/game_design), imported 2026-10-23, scrubbed"
---
# Round Loop, Teams and Respawn
Skills: [[skill_game_design]] (+ [[skill_scripting_luau]] [[skill_combat]])
Source: `roblox-docs/tutorials/gameplay-scripting`, `roblox-docs/tutorials/hit-detection-with-lasers`, `roblox-docs/tutorials/scoring-points`
- Round loop: Start -> Set Objective -> Track Points -> Display Results -> Reset Teams -> repeat.
- Teams service: Team objects with TeamColor (Mint, Carnation pink), AutoAssignable off, assign in script.
- Show team via name-tag tint and indicator arrow over teammates.
- Leaderboard: leaderstats folder with IntValue Points (setupPoints script in ServerScriptService).
- Laser hit detection: raycast from tool to mouse, clamp distance (e.g. MAX_LASER_DISTANCE 500), validate on server.
- Draw beam from startPosition to hit endPosition using a CFrame at the midpoint.
- Respawn: short force-field state UI ("Tagged - respawning").
- Keep constants (MAX_HEALTH, COOLDOWN) at top of the script.
Related: [[f_ui_design_process_hierarchy]] · [[f_core_scripting_patterns]]
Linked from: [[j_memory_stores_messaging_http]] · [[l_round_state_machine_patterns]] · [[n_teleport_gotchas]]
