> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-monetization
---
# Extras - Monetization

Added on top of the Drive notes in [[skill_monetization]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Checked:** "only ONE script may set ProcessReceipt", "return NotProcessedYet on failure" and "never grant from a client remote" all match the MarketplaceService docs.
- **Gap filled:** paid random items (loot boxes) must be hidden or disabled for players whose `PolicyService` says `ArePaidRandomItemsRestricted`.

## Original Luau example
```lua
-- Server: respect loot-box rules
local PolicyService = game:GetService("PolicyService")
local function canSellLootbox(player: Player): boolean
	local ok, info = pcall(PolicyService.GetPolicyInfoForPlayerAsync, PolicyService, player)
	return ok and not info.ArePaidRandomItemsRestricted
end
```

## Links
Drive hub: [[skill_monetization]] · Second Brain: Skill - Monetization · Second Brain Home · Index: [[Drive Import Home]]
