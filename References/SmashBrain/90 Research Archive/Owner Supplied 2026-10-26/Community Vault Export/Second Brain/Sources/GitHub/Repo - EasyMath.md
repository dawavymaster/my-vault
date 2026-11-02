> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/ve1yn/EasyMath"
---
# Repo - EasyMath

**Source:** https://github.com/ve1yn/EasyMath

## What it is
A small utility library: pathfinding helpers (linear Roblox pathfinding or smoothed 'advanced' mode, optional damage/animation), procedural tweens (Rotate, Hover) and TweenService helpers.

## Key concepts and lessons
- Pathfinding can target players, models, parts or positions; works with Humanoids and plain parts.
- Procedural Rotate/Hover loops (amount -1 = forever) for pickups and collectibles.
- Low stars; read the code before trusting it, but the API shape is a nice template.

## APIs and patterns
- PathfindingService:CreatePath / ComputeAsync / GetWaypoints

## Snippet (written for this vault, not copied)
```lua
local path = PathfindingService:CreatePath()
local ok = pcall(path.ComputeAsync, path, npc.PrimaryPart.Position, goal)
if ok and path.Status == Enum.PathStatus.Success then
	for _, wp in path:GetWaypoints() do
		if wp.Action == Enum.PathWaypointAction.Jump then hum.Jump = true end
		hum:MoveTo(wp.Position)
		hum.MoveToFinished:Wait()
	end
end
```

## Skills
- Skill - NPCs and AI
- Skill - Animation

## Related
- [[Repo - TweenPlus]]
- [[Repo - gue-hub (user)]]

## In my existing vault
- PathfindingService
- TweenService

Back to Second Brain Home
