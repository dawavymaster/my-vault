> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Procedural Generation Basics

Procedural generation builds levels, terrain or loot layouts from code and random numbers instead of placing everything by hand.

- **Seeded randomness:** `Random.new(seed)` with `:NextInteger(a, b)` / `:NextNumber()`. Same seed = same world, so you can save only the seed.
- **Noise:** `math.noise(x, y, z)` gives smooth Perlin noise (roughly -1 to 1, mostly near 0). Scale inputs (e.g. x/50) for hills.
- **Terrain:** sample noise for height, then [[Terrain WriteVoxels and FillBlock|FillBlock or WriteVoxels]] column by column.
- **Rooms and obbies:** clone prefab Models and place them with `PivotTo` at connector points.
- **Chunks:** generate in chunks near players and `task.wait()` between chunks to avoid freezing the server.
- **Gotcha:** `math.noise` returns 0 at whole-number inputs; add an offset like 0.5 or a seed offset.
- **Gotcha:** generated parts still count toward [[Part Count Performance|part limits]].

```lua
local h = math.noise(x / 60, z / 60, seed) * 40
```

## Links
[[Building and Physics]] · [[Roblox Terrain]] · [[Terrain WriteVoxels and FillBlock]] · [[PivotTo and Model Pivots]] · [[Part Count Performance]] · [[task Library]] · [[Roblox Wiki]]
