> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# PathfindingService

PathfindingService computes walkable paths around obstacles for NPCs and pets.

- `PathfindingService:CreatePath(agentParameters)` then `path:ComputeAsync(start, finish)`. The class page defaults are `AgentRadius` 2, `AgentHeight` 5, `AgentCanJump` true, `AgentCanClimb` false, `WaypointSpacing` 4, and `Costs` empty. Checked 2026-10-22 on [PathfindingService](https://create.roblox.com/docs/reference/engine/classes/PathfindingService).
- `FindPathAsync(start, finish)` is the older call. It still returns a `Path`, with `Status` `NoPath` when there is no route. It uses a default character, not your agent table.
- `path:ComputeAsync(start, finish)` yields. Continue only when `path.Status` is `Enum.PathStatus.Success`.
- `path:GetWaypoints()` returns points with `Action` (Walk or Jump).
- Move with `Humanoid:MoveTo(waypoint.Position)`. The walk times out after 8 seconds. See [[Humanoid MoveTo]].
- `path.Blocked` can fire for a waypoint behind the character, not only a later one. `Unblocked` exists. See [[Path Blocked]].
- [[PathfindingModifier]] names a region through `Label` and can mark enclosed parts traversable with `PassThrough`. `PathfindingLink` connects gaps (teleporters, ladders).
- Costs table: `{Water = 20, DangerZone = math.huge}` to avoid materials or labels.
- Gotcha: recomputing for many NPCs every frame is expensive; recompute on a timer or when the target moves far.

```lua
local path = PathfindingService:CreatePath({AgentCanJump = true})
path:ComputeAsync(npc.PrimaryPart.Position, target)
for _, wp in path:GetWaypoints() do
	npc.Humanoid:MoveTo(wp.Position)
	local reached = npc.Humanoid.MoveToFinished:Wait() -- false after the 8 second timeout
end
```

## Links
[[Engine Services]] - [[Path Blocked]] - [[Humanoid MoveTo]] - [[PathfindingModifier]] - Workspace - [[Roblox Physics]] - CollectionService - RunService - [[Roblox Wiki]]
