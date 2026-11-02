> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-terrain
---
# Extras - Terrain

Added on top of the Drive notes in [[skill_terrain]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Gap filled:** for big procedural terrain, write chunks with `Terrain:FillBlock` / `WriteVoxels` and `task.wait()` between chunks, so the server doesn't freeze.
- **Tip:** `math.noise` returns about −1..1 (mostly −0.5..0.5). Scale the inputs to around 1/50–1/200 of a stud for gentle hills.

## Original Luau example
```lua
-- Server: simple noise hills
local terrain = workspace.Terrain
local SIZE, STEP, SEED = 256, 8, math.random(1, 1e4)
for x = -SIZE, SIZE, STEP do
	for z = -SIZE, SIZE, STEP do
		local h = 20 + math.noise(x / 120, z / 120, SEED / 1000) * 30
		terrain:FillBlock(CFrame.new(x, h / 2, z), Vector3.new(STEP, h, STEP), Enum.Material.Grass)
	end
	task.wait()
end
```

## Links
Drive hub: [[skill_terrain]] · Second Brain: Skill - Procedural Generation and Terrain · Second Brain Home · Index: [[Drive Import Home]]
