> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-physics
---
# Extras - Physics

Added on top of the Drive notes in [[skill_physics]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Checked:** network ownership and constraint notes match the docs. Use `AlignOrientation`/`LinearVelocity` instead of deprecated BodyMovers (`BodyGyro`, `BodyVelocity`).
- **Gap filled:** a push-pad using `LinearVelocity`, the modern replacement for BodyVelocity.

## Original Luau example
```lua
-- Server: launch pad
local pad = script.Parent
pad.Touched:Connect(function(hit)
	local root = hit.Parent:FindFirstChild("HumanoidRootPart")
	if not root or root:FindFirstChild("Launch") then return end
	local att = root:FindFirstChild("RootAttachment")
	local lv = Instance.new("LinearVelocity")
	lv.Name, lv.Attachment0, lv.MaxForce = "Launch", att, math.huge
	lv.VectorVelocity = Vector3.new(0, 80, 0)
	lv.Parent = root
	game:GetService("Debris"):AddItem(lv, 0.2)
end)
```

## Links
Drive hub: [[skill_physics]] · Second Brain: Skill - Vehicles and Chassis · Skill - Player Movement and Character Controllers · Second Brain Home · Index: [[Drive Import Home]]
