> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Tower Defense Genre
Tower defense games have players place units along a path to stop waves of enemies. On Roblox they are usually co-op and unit-collection driven.

- **What it is:** pick a loadout of towers/units -> enter a match -> place and upgrade units with in-match cash -> survive waves -> earn currency to summon new units.
- **How to use:** separate the match economy (resets each game) from the meta economy (units, gems). Use a summon banner for units with clear odds. Waves should introduce one new enemy trait at a time (fast, armored, flying, boss).
- **Gotchas:** hundreds of enemies are expensive; move them on the server with simple path math and render visuals on clients rather than using Humanoids. Placement must be validated on the server (range, cost, overlap).
- **Social:** 4-player co-op lobbies, trading units, and endless mode leaderboards keep veterans busy.

```lua
-- enemy position from distance travelled along a path
local pos = path:GetPointAt(enemy.dist / path.Length)
```

## Links
[[Game Design]] · [[Eggs and Gacha]] · [[Boss Fight Design]] · [[Difficulty Curves]] · [[PvP vs PvE Design]] · [[Server Authority]] · [[Anime Games Genre]] · [[Roblox Wiki]]
