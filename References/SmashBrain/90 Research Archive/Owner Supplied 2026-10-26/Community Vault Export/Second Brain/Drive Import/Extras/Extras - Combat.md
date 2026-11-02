> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-combat
---
# Extras - Combat

Added on top of the Drive notes in [[skill_combat]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Gap filled (this folder only had a weapons kit note):** the server owns damage. The client sends "I swung" (with the aim direction at most). The server checks the cooldown, the range and line of sight, then applies damage.
- **Gap filled:** for melee hitboxes, use `workspace:GetPartBoundsInBox` or `GetPartsInPart` with `OverlapParams` once per swing. Don't use `Touched`, which is unreliable and easy to exploit.
- See [[j_server_security_validation]] and [[j_remote_events_delivery_rules]].

## Original Luau example
```lua
-- Server: melee hit check
local COOLDOWN, RANGE = 0.5, 6
local last = {}
remote.OnServerEvent:Connect(function(player)
	local char = player.Character
	local root = char and char:FindFirstChild("HumanoidRootPart")
	if not root or (os.clock() - (last[player] or 0)) < COOLDOWN then return end
	last[player] = os.clock()
	local params = OverlapParams.new()
	params.FilterDescendantsInstances = { char }
	params.FilterType = Enum.RaycastFilterType.Exclude
	local cf = root.CFrame * CFrame.new(0, 0, -RANGE / 2)
	local hit = {}
	for _, part in workspace:GetPartBoundsInBox(cf, Vector3.new(5, 5, RANGE), params) do
		local hum = part.Parent:FindFirstChildOfClass("Humanoid")
		if hum and not hit[hum] then hit[hum] = true; hum:TakeDamage(10) end
	end
end)
game:GetService("Players").PlayerRemoving:Connect(function(p) last[p] = nil end)
```

## Links
Drive hub: [[skill_combat]] · Second Brain: Skill - Security and Anti-Exploit · Skill - Networking and Client-Server · Second Brain Home · Index: [[Drive Import Home]]
