> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-game-design
source: "Google Drive folder 'aihivemind' (brain/game_design), imported 2026-10-23, scrubbed"
---
# Round State Machine Patterns (Dungeon Life, ROBLOX Battle)
Skills: [[skill_game_design]] (+ [[skill_scripting_luau]], [[skill_bug_fixing]])
Source: `JamieFristrom/dungeonlife` GameManagementModule.lua, GameServer.ts; `Shedletsky/Open-Source-Levels` ROBLOX Battle MainGameScript
- One server loop owns the round. Keep the state name in a replicated StringValue (`GameState`) plus `GameStateTime`, so clients/UI just watch `.Changed` instead of getting many remotes.
- Change state only through one `ChangeGameState(new)` helper: it logs, sends analytics (old, new, time spent), resets the timer. Free funnel data per phase.
- Dungeon Life phases: ServerInit -> Lobby -> load level (build while players pick) -> spawn monsters -> wait until >=1 hero -> prep countdown -> clear chars -> `wait(2)` breath (use `task.wait(2)` in new code; `wait()` is deprecated) -> LevelPlaying -> `SessionEnd<result>`.
- Battle phases: Lobby/Intermission -> vote (game type + map) -> "Get Ready" map-view timer -> spawn -> "Time Remaining" -> Outro camera -> show stats timer -> reset teams -> repeat.
- End of round = whichever comes first, timer or win event. Pattern:
  `local done = Instance.new("BindableEvent"); for _,e in {timeUp, winEv} do e:Once(function(...) done:Fire(...) end) end; local winner = done.Event:Wait()`
- Put the "is round over?" rule in a pure function `checkComplete(players, bossFloor, reachedExit) -> InProgress|TPK|Exit|Boss`. Dungeon Life unit-tests it; easy to test without a live server.
- On loss/wipe, wait a few "savoring" seconds before cleanup so players see the death/ending moment.
- Wrap the whole core loop in `pcall`; if it throws, log and kick everyone with a message instead of leaving a frozen, broken server.
- Every `while` poll needs a `task.wait()`; a loop with no yield locks the server (Dungeon Life comments warn of this).
- Between rounds: clean loose parts, clear teams, set `player.Neutral = true`, unload the game-type model with `ClearAllChildren`.
- HSP: phases Lobby (ranger station) -> Briefing -> Night in forest (timer vs. "all escaped"/"all caught") -> Ending screen -> back to lobby.
Related: [[f_rounds_teams_loop]] · [[h_round_based_arena_loop]] · [[l_campfire_objective_loop]] · hollow_state_pines (not imported)
Linked from: [[l_mob_squad_chase_ai]] · [[l_undead_spawn_ghost_fx]]
