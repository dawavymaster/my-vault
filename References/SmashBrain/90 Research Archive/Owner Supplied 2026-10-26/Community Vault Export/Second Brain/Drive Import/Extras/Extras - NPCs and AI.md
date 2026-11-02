> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-npcs-ai
---
# Extras - NPCs and AI

Added on top of the Drive notes in [[skill_npcs_ai]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Checked:** pcall `ComputeAsync`, check `Status`, and repath on `Blocked` match the PathfindingService docs.
- **Gap filled:** a minimal chase loop that repaths about every 0.4 s instead of every frame, and stops when the target leaves.

## Original Luau example
```lua
-- Server Script inside an NPC model
local PathfindingService = game:GetService("PathfindingService")
local npc = script.Parent
local hum, root = npc:WaitForChild("Humanoid"), npc:WaitForChild("HumanoidRootPart")
root:SetNetworkOwner(nil)
local path = PathfindingService:CreatePath({ AgentRadius = 2, AgentHeight = 5, AgentCanJump = true })
local function chase(target: BasePart)
	while target.Parent and hum.Health > 0 and (target.Position - root.Position).Magnitude < 120 do
		local ok = pcall(path.ComputeAsync, path, root.Position, target.Position)
		if ok and path.Status == Enum.PathStatus.Success then
			local wps = path:GetWaypoints()
			local wp = wps[math.min(3, #wps)]
			if wp.Action == Enum.PathWaypointAction.Jump then hum.Jump = true end
			hum:MoveTo(wp.Position)
		else
			hum:MoveTo(target.Position)
		end
		task.wait(0.4)
	end
end
```

## Links
Drive hub: [[skill_npcs_ai]] · Second Brain: Skill - NPCs and AI · Second Brain Home · Index: [[Drive Import Home]]
