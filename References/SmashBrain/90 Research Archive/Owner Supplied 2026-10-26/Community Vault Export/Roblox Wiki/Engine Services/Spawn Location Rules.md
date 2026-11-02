> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Spawn Location Rules

> [!success] Checked 2026-10-22
> [SpawnLocation](https://create.roblox.com/docs/reference/engine/classes/SpawnLocation).

Team color matching is on [[Teams and Spawn Locations]]. These rules are the rest of the class page.

- `Neutral` true lets any player spawn there, whatever their team. `Neutral` false is the team-color gate.
- If more than one spawn is eligible, the engine picks one at random. Two players who spawn one after the other can still land on the same spot.
- `Duration` is how long the spawn [[ForceField]] lasts. The default is 10 seconds. Zero means no force field is created, so `ChildAdded` and `DescendantAdded` do not fire for one. The page says that field protects against explosions and against weapons that use `TakeDamage` or otherwise look for a force field.
- `Enabled` false stops spawning and stops `AllowTeamChangeOnTouch`. `Touched` still fires.
- `AllowTeamChangeOnTouch` also sets `Player.Neutral` to the pad's `Neutral`. It does nothing while the pad is disabled.
- Adding a non-neutral spawn in Studio creates a `Team` for that `TeamColor` if one is missing. A script that creates the spawn, or a later property edit, does not. Set teams up yourself.

## Links
[[Teams and Spawn Locations]] · [[ForceField]] · [[Character Spawn Order]] · [[Players Service]] · [[Engine Services]]
