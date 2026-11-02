> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide]
---
# Guide - Obby Checkpoint System

**Use this for:** obbies, tower games and any stage-based progress that should survive death and rejoin.

## Setup
1. Make a folder `workspace.Checkpoints` and put **SpawnLocation** parts in it named `1`, `2`, `3`... (the stage numbers).
2. On each: `Neutral = true`, `AllowTeamChangeOnTouch = false`, `Duration = 0` (no spawn forcefield). Anchor them.
3. A `Stage` IntValue in leaderstats shows progress. Save it with your data system.

## Code (server)
```lua
local Players = game:GetService("Players")
local checkpoints = workspace.Checkpoints

Players.PlayerAdded:Connect(function(player)
	local leaderstats = Instance.new("Folder")
	leaderstats.Name = "leaderstats"
	local stage = Instance.new("IntValue")
	stage.Name = "Stage"
	stage.Value = 1 -- load the saved stage here
	stage.Parent = leaderstats
	leaderstats.Parent = player

	-- spawn on the saved checkpoint
	player.RespawnLocation = checkpoints:FindFirstChild(tostring(stage.Value))
	player.CharacterAdded:Connect(function(char)
		-- RespawnLocation handles respawns; this also fixes the very first spawn
		local cp = checkpoints:FindFirstChild(tostring(stage.Value))
		if cp then
			task.defer(function() char:PivotTo(cp.CFrame + Vector3.new(0, 3, 0)) end)
		end
	end)
end)

for _, cp in checkpoints:GetChildren() do
	local num = tonumber(cp.Name)
	if not num then continue end
	cp.Touched:Connect(function(hit)
		local player = Players:GetPlayerFromCharacter(hit.Parent)
		if not player then return end
		local hum = hit.Parent:FindFirstChildOfClass("Humanoid")
		if not hum or hum.Health <= 0 then return end
		local stage = player.leaderstats.Stage
		if num == stage.Value + 1 then -- only the NEXT stage counts (no skipping)
			stage.Value = num
			player.RespawnLocation = cp
		end
	end)
end
```

## Gotchas
- `num == stage.Value + 1` stops players (and exploiters teleporting) from skipping to the last stage. Use `num > stage.Value` instead if you allow shortcuts.
- `Player.RespawnLocation` only works with a SpawnLocation. Plain parts need the `PivotTo` in `CharacterAdded`.
- Kill bricks: `hum.Health = 0` on Touched (see Video - BrawlDev Scripting 14 FindFirstChild & WaitForChild).
- Selling a "skip stage" developer product: set `Stage += 1`, set `RespawnLocation`, then `player:LoadCharacter()`, all inside ProcessReceipt.

## Official / source docs
- https://create.roblox.com/docs/reference/engine/classes/SpawnLocation
- https://create.roblox.com/docs/reference/engine/classes/Player

## Related notes
- [[Guide - Leaderstats and Leaderboards]]
- [[Guide - ProfileStore Save System]]
- Video - BrawlDev Scripting 18 Final Game

## Skills
- Skill - Game Design
- Skill - Map Building
- Skill - Data Saving

## In my existing vault
- Obby Genre
- Spawn Location Rules
- Teams and Spawn Locations
- Leaderstats Convention

Back to Second Brain Home
