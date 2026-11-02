> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-avatar-characters
---
# Extras - Avatar Characters

Added on top of the Drive notes in [[skill_avatar_characters]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Gap filled:** to change a player's look in-game, use `Humanoid:ApplyDescription()` on the server with a copied `HumanoidDescription`. Don't swap parts by hand, because that breaks layered clothing.
- **Gap filled:** run the UGC Validation tool **before** uploading. Most rejections come from the triangle budget (rigid accessories are about 4k tris) and textures that are too big.

## Original Luau example
```lua
-- Server: give a player a hat by asset id (public catalog item)
local function addAccessory(player: Player, assetId: number)
	local hum = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
	if not hum then return end
	local desc = hum:GetAppliedDescription()
	desc.HatAccessory = (desc.HatAccessory ~= "" and desc.HatAccessory .. "," or "") .. assetId
	hum:ApplyDescription(desc)
end
```

## Links
Drive hub: [[skill_avatar_characters]] · Second Brain: Skill - Blender and Model Making · Skill - Animation · Second Brain Home · Index: [[Drive Import Home]]
