> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide]
---
# Guide - Game Passes and Developer Products Shop

**Game pass** = buy once, own forever (VIP, 2x coins, a gear). **Developer product** = buy again and again (coins, revives, skips). Both are created in Creator Hub > your experience > Monetization.

## Steps
1. Create the pass/product in Creator Hub and copy its **ID**.
2. Client: a shop button calls `PromptGamePassPurchase` / `PromptProductPurchase` (prompts may be called from a LocalScript).
3. Server: grant **game passes** on join (`UserOwnsGamePassAsync`) and right after purchase (`PromptGamePassPurchaseFinished`).
4. Server: grant **developer products** only in **`MarketplaceService.ProcessReceipt`**, and return `PurchaseGranted` only after the grant is saved.

## Client (LocalScript in the shop UI)
```lua
local MarketplaceService = game:GetService("MarketplaceService")
local player = game:GetService("Players").LocalPlayer
local VIP_PASS = 123456 -- your pass ID
local COINS_100 = 654321 -- your product ID

script.Parent.VipButton.Activated:Connect(function()
	MarketplaceService:PromptGamePassPurchase(player, VIP_PASS)
end)
script.Parent.CoinsButton.Activated:Connect(function()
	MarketplaceService:PromptProductPurchase(player, COINS_100)
end)
```

## Server (one Script for all purchases)
```lua
local MarketplaceService = game:GetService("MarketplaceService")
local Players = game:GetService("Players")
local VIP_PASS = 123456

local function giveVip(player) player:SetAttribute("VIP", true) end

Players.PlayerAdded:Connect(function(player)
	local ok, owns = pcall(MarketplaceService.UserOwnsGamePassAsync, MarketplaceService, player.UserId, VIP_PASS)
	if ok and owns then giveVip(player) end
end)

MarketplaceService.PromptGamePassPurchaseFinished:Connect(function(player, passId, wasPurchased)
	if wasPurchased and passId == VIP_PASS then giveVip(player) end
end)

local productHandlers = {
	[654321] = function(player, profile) profile.Data.Coins += 100 end,
}

MarketplaceService.ProcessReceipt = function(receiptInfo)
	local player = Players:GetPlayerByUserId(receiptInfo.PlayerId)
	local profile = player and Profiles[player] -- from your save system
	local handler = productHandlers[receiptInfo.ProductId]
	if not (player and profile and handler) then
		return Enum.ProductPurchaseDecision.NotProcessedYet -- Roblox retries later
	end
	-- idempotency: skip if this PurchaseId was already granted
	profile.Data.Purchases = profile.Data.Purchases or {}
	if not profile.Data.Purchases[receiptInfo.PurchaseId] then
		local ok = pcall(handler, player, profile)
		if not ok then return Enum.ProductPurchaseDecision.NotProcessedYet end
		profile.Data.Purchases[receiptInfo.PurchaseId] = true
	end
	profile:Save()
	return Enum.ProductPurchaseDecision.PurchaseGranted
end
```
(Trim old `Purchases` entries over time so the table doesn't grow forever.)

## Gotchas (from the official docs)
- Set `ProcessReceipt` **once**, in one server Script. Setting it twice replaces the first.
- **Never** grant developer products from `PromptProductPurchaseFinished`; it can fire without a completed purchase and doesn't retry.
- `NotProcessedYet` makes Roblox retry the receipt the next time the player joins, so a crash never loses a paid purchase.
- Listed developer products can be bought **outside your game** (store page), so `ProcessReceipt` must work even if the player has just joined.
- Roblox audits `ProcessReceipt` implementations; flagged products show in a banner under Creator Hub > Monetization.
- Game passes don't use `ProcessReceipt`. Ownership checks are cached, so also listen to `PromptGamePassPurchaseFinished` for instant grants.
- Prices and names: `MarketplaceService:GetProductInfo(id, Enum.InfoType.Product)` (or `Enum.InfoType.GamePass`) to show live prices in your shop UI.

## Official / source docs
- https://create.roblox.com/docs/production/monetization/passes
- https://create.roblox.com/docs/production/monetization/developer-products

## Related notes
- [[Guide - ProfileStore Save System]]
- [[Guide - RemoteEvent Security and Server Validation]]
- [[Guide - Tweening UI]]

## Skills
- Skill - Monetization
- Skill - UI and GUI
- Skill - Security and Anti-Exploit

## In my existing vault
- MarketplaceService
- Game Passes
- Game Pass Ownership
- Game Pass Prompt
- Developer Products
- ProcessReceipt
- ProcessReceipt Idempotency
- MarketplaceService Purchase Events

Back to Second Brain Home
