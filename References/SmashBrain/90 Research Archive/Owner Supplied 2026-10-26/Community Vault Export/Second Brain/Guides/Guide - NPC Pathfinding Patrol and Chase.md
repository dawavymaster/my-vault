> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide]
---
# Guide - NPC Pathfinding Patrol and Chase

**Use this for:** a guard or monster that walks a patrol route, spots a player it can see, chases them around walls, and goes back to patrolling when it loses them.

## Steps
1. Make an NPC rig with a **Humanoid** and **HumanoidRootPart**. Put a server **Script** inside it.
2. Call `root:SetNetworkOwner(nil)` so the server owns its physics (no stutter when a player walks near).
3. Make a folder `PatrolPoints` in Workspace with anchored, invisible, `CanCollide = false` parts named `1`, `2`, `3`...
4. Create one path: `PathfindingService:CreatePath({ AgentRadius = 2, AgentHeight = 5, AgentCanJump = true })`. Add `Costs = { Water = 20 }` or a `PathfindingModifier` label (e.g. `DangerZone = math.huge`) to steer it.
5. To walk: `path:ComputeAsync(start, goal)` inside `pcall`, check `path.Status == Enum.PathStatus.Success`, then go through `path:GetWaypoints()` with `Humanoid:MoveTo(wp.Position)` + `Humanoid.MoveToFinished:Wait()`. If `wp.Action == Enum.PathWaypointAction.Jump`, set `Humanoid.Jump = true`.
6. Listen to `path.Blocked` and recompute when something moves into the way.
7. **Detect a target:** nearest living player within range **and** a raycast from the NPC that reaches that player's character (line of sight).
8. **Chase:** re-path toward the moving target every ~0.5 s instead of walking a whole stale path.

## Code (server Script inside the NPC model)
```lua
local PathfindingService = game:GetService("PathfindingService")
local Players = game:GetService("Players")
local Workspace = game:GetService("Workspace")

local npc = script.Parent
local humanoid = npc:WaitForChild("Humanoid")
local root = npc:WaitForChild("HumanoidRootPart")
root:SetNetworkOwner(nil)

local SIGHT, LOSE_RANGE, REPATH = 40, 60, 0.5
local PATROL_SPEED, CHASE_SPEED = 10, 20

local points = Workspace:WaitForChild("PatrolPoints"):GetChildren()
table.sort(points, function(a, b) return (tonumber(a.Name) or 0) < (tonumber(b.Name) or 0) end)

local path = PathfindingService:CreatePath({ AgentRadius = 2, AgentHeight = 5, AgentCanJump = true })
local sightParams = RaycastParams.new()
sightParams.FilterType = Enum.RaycastFilterType.Exclude
sightParams.FilterDescendantsInstances = { npc }

local function findTarget(range: number): BasePart?
	local best, bestDist = nil, range
	for _, player in Players:GetPlayers() do
		local char = player.Character
		local hrp = char and char:FindFirstChild("HumanoidRootPart")
		local hum = char and char:FindFirstChildOfClass("Humanoid")
		if hrp and hum and hum.Health > 0 then
			local offset = hrp.Position - root.Position
			if offset.Magnitude < bestDist then
				local hit = Workspace:Raycast(root.Position, offset, sightParams)
				if hit and hit.Instance:IsDescendantOf(char) then
					best, bestDist = hrp, offset.Magnitude
				end
			end
		end
	end
	return best
end

-- Walk toward goal; stop early when shouldStop() returns true.
local function walkTo(goal: Vector3, shouldStop: () -> boolean)
	local ok = pcall(function() path:ComputeAsync(root.Position, goal) end)
	if not ok or path.Status ~= Enum.PathStatus.Success then
		task.wait(1) -- unreachable for now; try again later
		return
	end
	local blocked = false
	local conn = path.Blocked:Connect(function() blocked = true end)
	for i, wp in path:GetWaypoints() do
		if i == 1 then continue end -- first waypoint is where we stand
		if blocked or shouldStop() or humanoid.Health <= 0 then break end
		if wp.Action == Enum.PathWaypointAction.Jump then humanoid.Jump = true end
		humanoid:MoveTo(wp.Position)
		humanoid.MoveToFinished:Wait()
	end
	conn:Disconnect()
end

local index = 1
while humanoid.Health > 0 do
	local target = findTarget(SIGHT)
	if target then
		humanoid.WalkSpeed = CHASE_SPEED
		local started = os.clock()
		walkTo(target.Position, function()
			return os.clock() - started > REPATH
				or not target.Parent
				or (target.Position - root.Position).Magnitude > LOSE_RANGE
		end)
	else
		humanoid.WalkSpeed = PATROL_SPEED
		walkTo(points[index].Position, function() return findTarget(SIGHT) ~= nil end)
		index = index % #points + 1
	end
	task.wait() -- always yield so a failing loop can't freeze the server
end
```
Add damage when close with a cooldown (see [[Guide - Tools and Combat Hitboxes]]).

## Gotchas
- `MoveTo` **times out after 8 seconds**; `MoveToFinished` then fires with `reached = false`. Use waypoints so each leg is short.
- `ComputeAsync` can error (wrap in `pcall`) or return a non-Success status: start and goal more than **3,000 studs** apart, the 20,000-node budget runs out in big mazes, or agent settings can't fit (e.g. `AgentHeight` taller than a doorway, or the only way needs a jump but `AgentCanJump = false`).
- Turn on **Navigation mesh** in Studio's visualization options to see where agents can walk.
- Many NPCs: don't raycast for every player every frame. Check targets a few times per second and stagger NPCs. Static NPCs don't need a Humanoid at all ([[Reference - Performance Checklist]]).
- Client-side pathfinding with StreamingEnabled can fail because the goal isn't streamed in. Run NPC AI on the server.
- `PathfindingModifier` with `PassThrough = true` lets agents path through doors they can open.

## Official / source docs
- https://create.roblox.com/docs/characters/pathfinding
- https://create.roblox.com/docs/reference/engine/classes/Path
- https://create.roblox.com/docs/reference/engine/classes/Humanoid

## Related notes
- [[Guide - Raycasting and Projectiles]]
- [[Guide - Tools and Combat Hitboxes]]
- [[Guide - CollectionService Tags]]
- [[Reference - Performance Checklist]]
- Repo - EasyMath
- Repo - JamieFristrom dungeonlife

## Skills
- Skill - NPCs and AI
- Skill - Scripting (Luau)
- Skill - Performance

## In my existing vault
- PathfindingService
- Humanoid Basics
- Network Ownership of Parts

Back to Second Brain Home
