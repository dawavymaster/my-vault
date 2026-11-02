> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Party and Minigame Genre
Party games rotate quick rounds (spleef, color match, tag, trivia) in one server, with a lobby between rounds. They are friend-group games with low stakes and instant restarts.

- **What it is:** lobby -> vote/random minigame -> 1 to 3 minute round -> winners get coins -> back to lobby. Coins buy cosmetics or titles.
- **How to use:** build each minigame as a module with `Start`, `Stop` and `GetWinners`, and one round manager that picks and runs them. Eliminated players spectate or play a side game so they are never idle.
- **Gotchas:** rounds need a minimum player count; add bots or a solo mode for empty servers. Late joiners should wait in the lobby, not drop into a running round.
- **Retention:** new minigame per update is an easy live-ops cadence.

```lua
local game = Minigames[math.random(#Minigames)]
game.Start(players); task.wait(game.Duration); local w = game.GetWinners()
```

## Links
[[Game Design]] · [[Social Play Co-op Trading and Guilds]] · [[Live-Ops Content Cadence]] · [[Story Games Genre]] · [[PvP vs PvE Design]] · [[ModuleScripts]] · [[Roblox Wiki]]
