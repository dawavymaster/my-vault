> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/mustafakhafaji/mineblox"
---
# Repo - mineblox voxel engine

**Source:** https://github.com/mustafakhafaji/mineblox

## What it is
A Minecraft/Terraria-style voxel engine in Luau (74 stars).

## Key concepts and lessons
- Renders chunks procedurally using **EditableMesh** and **EditableImage** (no Parts), culling hidden faces.
- Terrain shape from fractal noise + spline maps; chunks are generated in stages for multithreading.
- Stores block data in `u8` **buffers** for memory efficiency.
- Planned: biomes, spaghetti/cheese caves.

## APIs and patterns
- `AssetService:CreateEditableMesh()`
- `buffer.create`, `buffer.writeu8`
- `math.noise` layered (octaves)
- Parallel Luau (Actors)

## Snippet (written for this vault, not copied)
```lua
local buf = buffer.create(16*16*16)
buffer.writeu8(buf, index, BLOCK_STONE)
```

## Skills
- Skill - Procedural Generation and Terrain
- Skill - Performance
- Skill - Scripting (Luau)

## Related
- [[Gist - stravant Terrain Generator]]
- [[Gist - BomberFish Perlin Terrain]]

## In my existing vault
- Luau buffer Library
- EditableMesh Limits
- math.noise
- Luau Parallel Luau and Actors

Back to Second Brain Home
