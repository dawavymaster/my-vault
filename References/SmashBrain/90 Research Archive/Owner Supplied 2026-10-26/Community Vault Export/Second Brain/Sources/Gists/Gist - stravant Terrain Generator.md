> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/gist]
source: "https://gist.github.com/stravant/3929795"
---
# Gist - stravant Terrain Generator

**Source:** https://gist.github.com/stravant/3929795

## What it is
A big (45 KB) classic terrain generator by stravant: cached Perlin noise, progress GUI, profiling, trees and game locations.

## Key concepts and lessons
- Noise is the expensive part, but it's predictable, so pre-generate and cache it (`ForcePregenCache`).
- Show a progress GUI during long generation and `pause()` to yield so the server doesn't freeze.
- Simple profiling (`begin_profile` / `end_profile`) to find slow steps.
- Old API era (2012); modern equivalent is `Terrain:FillBlock` / `WriteVoxels`.

## APIs and patterns
- Terrain:FillBlock / WriteVoxels (modern)
- math.noise

## Snippet (written for this vault, not copied)
```lua
for x = 0, 64 do for z = 0, 64 do
  local h = math.noise(x/32, z/32) * 20 + 20
  workspace.Terrain:FillBlock(CFrame.new(x*4, h/2, z*4), Vector3.new(4, h, 4), Enum.Material.Grass)
end end
```

## Skills
- Skill - Procedural Generation and Terrain
- Skill - Map Building
- Skill - Performance

## Related
- [[Gist - BomberFish Perlin Terrain]]
- [[Repo - mineblox voxel engine]]

## In my existing vault
- Terrain WriteVoxels and FillBlock
- math.noise
- Roblox Terrain

Back to Second Brain Home
