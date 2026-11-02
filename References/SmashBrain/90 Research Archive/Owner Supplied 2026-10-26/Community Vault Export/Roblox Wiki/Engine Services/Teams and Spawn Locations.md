> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Teams and Spawn Locations

> [!success] Checked 2026-10-22
> [Team](https://create.roblox.com/docs/reference/engine/classes/Team) and [Teams](https://create.roblox.com/docs/reference/engine/classes/Teams).

A `Team` only works as a direct child of the `Teams` service. `Teams:GetTeams()` ignores a team parented anywhere else, including under another team.

Built-in behavior, with no script:

- The name over the character uses `Team.TeamColor`. Default team features key off that BrickColor, not the team's name.
- Setting `Player.TeamColor` moves `Player.Team` to the team with that color.
- On join, the player goes to the `AutoAssignable` team with the fewest players. If none is auto-assignable, `Player.Neutral` becomes true.
- Auto-assign balances joins. It does not rebalance when someone leaves.
- `Player.Neutral = true` hides them from the team without clearing `Player.Team` or `Player.TeamColor`.
- A `SpawnLocation` with `Neutral` false only accepts players whose `TeamColor` matches `SpawnLocation.TeamColor`.
- `AllowTeamChangeOnTouch` true sets the player's `TeamColor` to the pad's color when the character touches it.
- `Team:GetPlayers()` is who is on that team right now.

`Team.Score` and `Team.AutoColorCharacters` are deprecated. Score does not save with the place. Do not color characters by turning AutoColorCharacters on.

## Links
[[Players Service]] · [[Spawn Location Rules]] · [[Engine Services]]
