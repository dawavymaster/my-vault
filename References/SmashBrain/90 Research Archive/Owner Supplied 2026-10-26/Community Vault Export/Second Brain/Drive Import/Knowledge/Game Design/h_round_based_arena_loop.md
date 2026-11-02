> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-game-design
source: "Google Drive folder 'aihivemind' (brain/game_design), imported 2026-10-23, scrubbed"
---
# Round-Based Arena Game Loop
Skills: [[skill_game_design]] (+ [[skill_scripting_luau]], [[skill_map_building]])
Source: `roblox-docs/education/battle-royale-series/*`, `education/legacy/roundBased_*`, `education/legacy/arena*`
- Loop states: Lobby/intermission (timer) -> send players to match -> compete -> winner or time out -> cleanup -> back to lobby.
- Keep a status TextLabel at top center for every state: "Get Ready!", "Players Left: 4 / Time Left: 8", "Winner is Player 2", "Time ran out!".
- Server prints/logs per state ("Intermission over", "Game ended with: FoundWinner / TimerUp") make testing in the Client/Server split easy.
- Give weapons only during the match and remove them in cleanup; spawn players on separate SpawnLocations around the arena.
- Graybox the arena first (square/circle walls, cover blocks) and playtest before art pass.
- Obstacle layout: symmetric, few clear lanes = balanced; too many blockers = confusing paths. Mirror cover for both teams.
- Keep settings (timer lengths, min players) in a GameSettings ModuleScript in ServerStorage.
- HSP: same state machine fits night rounds - lobby (ranger station), night phase, survivors/time-out result.
Related: [[h_quest_onboarding_design]] · hollow_state_pines (not imported) · [[h_edu_series_map]]
Used in: hsp_config (not imported) · hsp_forest (not imported) · [[lesson_lobby_composition_rejected]] · [[lesson_pavement_rejected]]
Linked from: [[l_round_state_machine_patterns]]
