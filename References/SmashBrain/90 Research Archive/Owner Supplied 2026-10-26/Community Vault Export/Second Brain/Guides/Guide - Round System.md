> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide]
---
# Guide - Round System

**Use this for:** minigames, PvP arenas, survival rounds, any "Intermission > Round > Results" loop.

## Design
- One server Script runs the loop. It's the only thing that changes game state.
- State lives in **attributes** on a shared object (e.g. `ReplicatedStorage.RoundState`), so every client UI can read it with `GetAttributeChangedSignal`, with no remote needed.
- Keep a lobby SpawnLocation and map spawns. Teleport with `PivotTo`, or use team spawns plus `LoadCharacter`.

## Code (server)
```lua
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local INTERMISSION, ROUND_TIME, MIN_PLAYERS = 15, 90, 2
local state = ReplicatedStorage:WaitForChild("RoundState") -- a Configuration/Folder
local mapSpawns = workspace.Map.Spawns:GetChildren()
local lobby = workspace.Lobby.SpawnLocation

local function setStatus(phase, timeLeft)
	state:SetAttribute("Phase", phase)
	state:SetAttribute("TimeLeft", timeLeft)
end

local function countdown(phase, seconds, stopEarly)
	for t = seconds, 0, -1 do
		setStatus(phase, t)
		if stopEarly and stopEarly() then break end
		task.wait(1)
	end
end

while true do
	-- 1. wait for enough players
	while #Players:GetPlayers() < MIN_PLAYERS do
		setStatus("Waiting", 0)
		task.wait(1)
	end
	-- 2. intermission
	countdown("Intermission", INTERMISSION)

	-- 3. start: teleport everyone alive into the map
	local alive = {}
	for i, player in Players:GetPlayers() do
		local char = player.Character
		local hum = char and char:FindFirstChildOfClass("Humanoid")
		if hum and hum.Health > 0 then
			local spawnPart = mapSpawns[(i - 1) % #mapSpawns + 1]
			char:PivotTo(spawnPart.CFrame + Vector3.new(0, 3, 0))
			alive[player] = true
			hum.Died:Once(function() alive[player] = nil end)
		end
	end
	local function aliveCount() local n = 0 for _ in alive do n += 1 end return n end

	-- 4. round: ends on time-out or when 1 or fewer players are left
	countdown("Round", ROUND_TIME, function() return aliveCount() <= 1 end)

	-- 5. results + reset
	for player in alive do
		if player.Parent then
			player.leaderstats.Wins.Value += 1
			if player.Character then player.Character:PivotTo(lobby.CFrame + Vector3.new(0, 3, 0)) end
		end
	end
	setStatus("Results", 5)
	task.wait(5)
end
```

## Client UI
```lua
local state = game.ReplicatedStorage:WaitForChild("RoundState")
local label = script.Parent.StatusLabel
local function refresh()
	label.Text = `{state:GetAttribute("Phase")}: {state:GetAttribute("TimeLeft")}`
end
state:GetAttributeChangedSignal("TimeLeft"):Connect(refresh)
refresh()
```

## Gotchas
- Players leaving mid-round: check `player.Parent` before touching them (done above), and remove them from `alive` on `PlayerRemoving`.
- Don't `while true do` without a `task.wait`; it freezes the server.
- For team games, follow the official add-rounds tutorial: reset team points, set the lobby SpawnLocation's `Neutral = false` so players spawn with their team, and respawn everyone into the neutral lobby when the round ends.
- Load maps from ServerStorage (`map:Clone().Parent = workspace`) and `Destroy()` them after, to keep memory flat.

## Official / source docs
- https://create.roblox.com/docs/tutorials/curriculums/gameplay-scripting/add-rounds

## Related notes
- [[Guide - Leaderstats and Leaderboards]]
- [[Guide - Tweening UI]]
- [[Guide - Obby Checkpoint System]]

## Skills
- Skill - Game Design
- Skill - Scripting (Luau)
- Skill - Networking and Client-Server

## In my existing vault
- Core Loop Design
- Teams and Spawn Locations
- Spawn Location Rules
- Instance Attributes
- task Library

Back to Second Brain Home
