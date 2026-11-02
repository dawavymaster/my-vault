> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [deep-dive, type/system, genre/tower-defense]
created: 2026-10-23
---
# Deep Dive - Tower Defense Waves and Targeting

**What this is:** the three core systems of a tower defense (TD) game. (1) Enemies walk a path. (2) Waves spawn them. (3) Towers pick a target and shoot. There's also a section on **server-checked tower placement**. All code is original and server-side unless it says otherwise.
**Gap it fills:** the vault has NPC pathfinding (Guide - NPC Pathfinding Patrol and Chase) and round systems (Guide - Round System), but nothing on waypoint movement for many enemies or tower targeting.

## Big design choice: Humanoids or plain parts?
| Option | Good | Bad |
|---|---|---|
| Humanoid enemies + `Humanoid:MoveTo()` | quick, animations work | heavy with 100+ enemies. **`MoveTo` times out after 8 seconds** if the goal isn't reached, so long path segments need repeated calls |
| Anchored models moved by one script (below) | cheap, exact, no physics | you animate them yourself |

Most TD games end up with option 2. One loop on `RunService.Heartbeat` moves every enemy with `PVInstance:PivotTo()`.

## Setup in Studio
- `workspace.Path`: a Folder of small anchored, invisible Parts named `1`, `2`, `3`... in walking order.
- `workspace.Enemies`: an empty Folder.
- `ServerStorage.EnemyTemplates`: enemy Models (each with a `PrimaryPart`).
- `workspace.Towers`: placed towers go here.

## 1. Movement: one loop for all enemies
```lua
local RunService = game:GetService("RunService")
local ServerStorage = game:GetService("ServerStorage")

local pathFolder = workspace:WaitForChild("Path")
local waypoints: { Vector3 } = {}
for i = 1, #pathFolder:GetChildren() do
	table.insert(waypoints, pathFolder:FindFirstChild(tostring(i)).Position)
end

local enemies = {} -- list of records; the model is just the visual
local baseHealth = 100

local function spawnEnemy(kind: string, health: number, speed: number)
	local model = ServerStorage.EnemyTemplates[kind]:Clone()
	model:PivotTo(CFrame.new(waypoints[1]))
	model.Parent = workspace.Enemies
	table.insert(enemies, {
		Model = model, Health = health, Speed = speed,
		Pos = waypoints[1], Next = 2, Travelled = 0,
	})
end

RunService.Heartbeat:Connect(function(dt)
	for i = #enemies, 1, -1 do -- backwards so table.remove is safe
		local e = enemies[i]
		if e.Health <= 0 then
			e.Model:Destroy()
			table.remove(enemies, i)
			continue
		end
		local goal = waypoints[e.Next]
		local toGoal = goal - e.Pos
		local step = e.Speed * dt
		if toGoal.Magnitude <= step then
			e.Pos = goal
			e.Next += 1
			if e.Next > #waypoints then -- reached the base
				baseHealth -= math.ceil(e.Health / 10)
				e.Model:Destroy()
				table.remove(enemies, i)
				continue
			end
		else
			e.Pos += toGoal.Unit * step
		end
		e.Travelled += step
		e.Model:PivotTo(CFrame.lookAt(e.Pos, waypoints[e.Next]))
	end
end)
```
`Travelled` is the key number. It says how far along the path each enemy is, which is what "First" targeting needs.

## 2. Waves: data, not code
```lua
local WAVES = {
	{ { Kind = "Basic", Count = 8, Gap = 1.0, Health = 20, Speed = 6 } },
	{ { Kind = "Basic", Count = 12, Gap = 0.7, Health = 25, Speed = 6 },
	  { Kind = "Fast", Count = 4, Gap = 1.5, Health = 15, Speed = 12 } },
	{ { Kind = "Tank", Count = 3, Gap = 3.0, Health = 200, Speed = 3 } },
}

local function runWave(wave)
	for _, group in wave do
		for _ = 1, group.Count do
			spawnEnemy(group.Kind, group.Health, group.Speed)
			task.wait(group.Gap)
		end
	end
	while #enemies > 0 and baseHealth > 0 do -- wait until the wave is cleared
		task.wait(0.5)
	end
end

task.spawn(function()
	for number, wave in WAVES do
		if baseHealth <= 0 then break end
		workspace:SetAttribute("Wave", number) -- clients read this for the HUD
		runWave(wave)
		task.wait(5) -- break between waves (pay wave bonus here)
	end
end)
```
Balancing tip: make enemy health grow faster than one tower's damage, so players have to upgrade or build more. A simple curve: `health = base * 1.15 ^ waveNumber`. Economy balancing: h_virtual_economy_balancing.

## 3. Targeting: choose, then shoot
Each tower is a Model in `workspace.Towers` with attributes `Range`, `Damage`, `Cooldown` and `Mode` (`"First"`, `"Strongest"` or `"Closest"`).

```lua
local function pickTarget(tower: Model)
	local origin = tower:GetPivot().Position
	local range = tower:GetAttribute("Range")
	local mode = tower:GetAttribute("Mode") or "First"
	local best, bestScore = nil, -math.huge
	for _, e in enemies do
		if e.Health <= 0 then continue end
		local dist = (e.Pos - origin).Magnitude
		if dist > range then continue end
		local score
		if mode == "Strongest" then
			score = e.Health
		elseif mode == "Closest" then
			score = -dist
		else -- "First" = furthest along the path
			score = e.Travelled
		end
		if score > bestScore then
			best, bestScore = e, score
		end
	end
	return best
end

local function runTower(tower: Model)
	while tower.Parent do
		local target = pickTarget(tower)
		if target then
			target.Health -= tower:GetAttribute("Damage")
			-- tell clients to draw a shot effect (visual only):
			-- ShotEffect:FireAllClients(tower, target.Model)
		end
		task.wait(tower:GetAttribute("Cooldown"))
	end
end
```
Why a distance loop and not physics? We already have every enemy's position in a table, so checking distances is cheap and exact. With hundreds of enemies, a spatial query works too: `workspace:GetPartBoundsInRadius(position, radius, params)`, with `OverlapParams.IncludeInstances = { workspace.Enemies }`. New work should use `IncludeInstances` / `ExcludeInstances`; the docs say they replace `FilterDescendantsInstances` + `FilterType`.

## 4. Placing towers safely (server checks)
The client shows a ghost preview and sends **only** the tower name and a position. The server decides everything else.

```lua
local Players = game:GetService("Players")
local PlaceTower = game:GetService("ReplicatedStorage"):WaitForChild("PlaceTower") -- RemoteEvent

local TOWER_COST = { Archer = 100, Cannon = 250 }
local MIN_PATH_DISTANCE = 4
local MIN_TOWER_SPACING = 3

local function nearPath(pos: Vector3): boolean
	for i = 1, #waypoints - 1 do
		local a, b = waypoints[i], waypoints[i + 1]
		local ab = b - a
		local t = math.clamp((pos - a):Dot(ab) / ab:Dot(ab), 0, 1)
		if (a + ab * t - pos).Magnitude < MIN_PATH_DISTANCE then
			return true
		end
	end
	return false
end

PlaceTower.OnServerEvent:Connect(function(player, towerName, pos)
	if typeof(towerName) ~= "string" or typeof(pos) ~= "Vector3" then return end
	local cost = TOWER_COST[towerName]
	local cash = player:FindFirstChild("leaderstats") and player.leaderstats:FindFirstChild("Cash")
	if not cost or not cash or cash.Value < cost then return end
	if nearPath(pos) then return end
	for _, other in workspace.Towers:GetChildren() do
		if (other:GetPivot().Position - pos).Magnitude < MIN_TOWER_SPACING then return end
	end
	-- (also check pos is on a "placeable" floor with a downward workspace:Raycast)
	cash.Value -= cost
	local tower = ServerStorage.TowerTemplates[towerName]:Clone()
	tower:PivotTo(CFrame.new(pos))
	tower:SetAttribute("OwnerId", player.UserId)
	tower.Parent = workspace.Towers
	task.spawn(runTower, tower)
end)
```
This follows the checklist in Guide - RemoteEvent Security and Server Validation: check types, look up prices on the server, never trust client numbers. Raycast details: Guide - Raycasting and Projectiles.

## Performance notes
- Moving many models on the server means replicating their positions every frame. Fine for a few dozen enemies. Bigger games often send only "spawned / died" events and let each client move its own copy of the visuals along the same waypoints. The server keeps the real positions in the table. (This is a design pattern, not an API; test it before you commit.)
- Turn off `CanCollide`, `CanTouch` and `CanQuery` on enemy parts that don't need them.
- More tips: Reference - Performance Checklist.

## Practice tasks
1. Add a "Slow" tower that halves `e.Speed` for 2 seconds (save the original speed in the record).
2. Add upgrade levels: a ProximityPrompt on each tower that raises Damage and Range for Cash.
3. Show a "Wave X" banner on clients with `workspace:GetAttributeChangedSignal("Wave")`.

## Related
- Skill - NPCs and AI
- Skill - Game Design
- Skill - Networking and Client-Server
- Guide - Round System
- Guide - RemoteEvent Security and Server Validation
- a_classic_genre_layouts
- [[Deep Dive - Genre Design Breakdown]]
- [[Deep Dives Index]]

## Sources
- https://create.roblox.com/docs/reference/engine/classes/Humanoid (MoveTo, 8-second timeout, MoveToFinished)
- https://create.roblox.com/docs/reference/engine/classes/PVInstance (PivotTo, GetPivot)
- https://create.roblox.com/docs/reference/engine/classes/RunService (Heartbeat)
- https://create.roblox.com/docs/reference/engine/classes/WorldRoot (GetPartBoundsInRadius, Raycast)
- https://create.roblox.com/docs/reference/engine/datatypes/OverlapParams (IncludeInstances, ExcludeInstances, older FilterDescendantsInstances)
- https://create.roblox.com/docs/reference/engine/datatypes/CFrame (CFrame.lookAt)
- https://create.roblox.com/docs/reference/engine/datatypes/Vector3 (Magnitude, Unit, Dot)
- https://create.roblox.com/docs/reference/engine/classes/RemoteEvent (OnServerEvent, FireAllClients)
- https://create.roblox.com/docs/reference/engine/classes/BasePart (CanCollide, CanTouch, CanQuery)
