> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/gist]
source: "https://gist.github.com/BomberFish/b4be64291c5553f4d165ebd433a7e44d"
---
# Gist - BomberFish Perlin Terrain

**Source:** https://gist.github.com/BomberFish/b4be64291c5553f4d165ebd433a7e44d

## What it is
A short Perlin-noise terrain generator that spawns small parts as terrain using `math.noise`, seeded from `os.clock()`.

## Key concepts and lessons
- Seed with randomness, sample noise on a grid, turn height into part position.
- Localizes math functions for speed (`local floor = math.floor`).
- Its own TODO list is the lesson: render only around the player and make worlds infinite (chunking).
- Parts-as-terrain gets slow fast; use Terrain voxels or EditableMesh for big maps.

## APIs and patterns
- math.noise
- math.randomseed

## Skills
- Skill - Procedural Generation and Terrain
- Skill - Performance

## Related
- [[Gist - stravant Terrain Generator]]
- [[Repo - mineblox voxel engine]]

## In my existing vault
- math.noise
- Luau Performance Tips

Back to Second Brain Home
