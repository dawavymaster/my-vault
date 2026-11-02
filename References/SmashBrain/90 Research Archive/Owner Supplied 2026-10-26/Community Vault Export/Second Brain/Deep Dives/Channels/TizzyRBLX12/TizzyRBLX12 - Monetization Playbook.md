> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [deep-dive, type/technique, source/youtube, monetization, luau]
created: 2026-10-23
source: https://www.youtube.com/@TizzyRBLX12
videos: [zoz3PSMqets, LZOohZHsJus, _JyiKfNNqls, nggNvUILQ1I, RQe-MLgY_Zc]
---
# TizzyRBLX12 - Monetization Playbook

Part of [[TizzyRBLX12 Channel Overview]] · Hubs: Skill - Monetization · Extras - Monetization · Guide - Game Passes and Developer Products Shop

**Main sources:** [Monetization Explained Like You're 5](https://www.youtube.com/watch?v=zoz3PSMqets), [My Game Makes .../mo (38K CCU)](https://www.youtube.com/watch?v=LZOohZHsJus), [3 Viral Games in a Row](https://www.youtube.com/watch?v=_JyiKfNNqls).

## Core idea: products solve a pain
"Products should feel like a MUST have, not a nice to have." Find the pain by watching players and reading feedback, then sell the relief.

![[TizzyRBLX12 - Products Solve a Pain.jpg]]
*From the monetization video's whiteboard: each product mapped to the pain it removes. Webcam masked.*

| Pain the player feels | Product | Type |
|---|---|---|
| "I don't want my stuff stolen while I'm AFK" | 24-hour base lock | consumable dev product |
| "I don't want to look like a casual" | Limited items with real scarcity | consumable / limited |
| "I don't want to miss huge gains" (loss aversion) | 2× offline earnings, **offered at the moment you collect** | consumable (was a game pass, did better as a product) |
| "I don't want to wait and grind" | small speed or skip boosts | consumable |

## Rules
- **Prefer consumable developer products over one-time game passes.** Repeat purchases raise **"7-day spend days per user"** (how many of the last 7 days a payer spent on). That's the stat the channel optimizes.
- **Cheap entry tiers.** 5–9 Robux items convert first-time payers, and payers who've bought once buy again. Use them as a loss-leader for the first purchase.
- **Tiered packs.** Starter / Pro / OP packs, sized like "small, medium, large fries". Most buyers pick the middle.
- **Whale sinks.** High-end limiteds and big bundles. The channel says adding them roughly doubled average Robux per daily user.
- **Multiple purchase pathways:** a HUD shop button, a "+" next to the currency, a product offered at the moment it's relevant (offline earnings when you collect), the shop opening after repeated "not enough cash" failures (capped per session), and **physical product stands at foot-traffic points**, e.g. the lock button placed nearest the base entrance.
- **Launch with monetization in.** Shipping without products wastes the launch spike and the algorithm's first read.
- **Don't** sell raw cash packs or overpowered items that break the economy for everyone ([[TizzyRBLX12 - Progression and Economy Tuning]]).
- **Low-dev-time genres** (quiz, clicker, simple simulators) can earn with a single dev product if the theme is in demand.

## Luau illustration 1: a stacking "base lock" developer product
*Original example, not run. Verified: `MarketplaceService.ProcessReceipt` callback, `Enum.ProductPurchaseDecision.PurchaseGranted` / `NotProcessedYet`, `Players:GetPlayerByUserId`, `Instance:SetAttribute`. The docs also list the newer `MarketplaceService:BindReceiptHandler` as an alternative.*

```lua
-- Script in ServerScriptService (only ONE script in the game may set ProcessReceipt)
local MarketplaceService = game:GetService("MarketplaceService")
local Players = game:GetService("Players")

local BASE_LOCK_PRODUCT_ID = 0 -- replace with your developer product id
local LOCK_SECONDS = 24 * 60 * 60

local grantByProduct = {
	[BASE_LOCK_PRODUCT_ID] = function(player: Player): boolean
		local now = os.time()
		local lockedUntil = player:GetAttribute("BaseLockedUntil") or 0
		-- buying again while locked extends the lock instead of wasting it
		player:SetAttribute("BaseLockedUntil", math.max(lockedUntil, now) + LOCK_SECONDS)
		return true
	end,
}

MarketplaceService.ProcessReceipt = function(receiptInfo)
	local player = Players:GetPlayerByUserId(receiptInfo.PlayerId)
	if not player then
		return Enum.ProductPurchaseDecision.NotProcessedYet -- retried when they rejoin
	end
	local grant = grantByProduct[receiptInfo.ProductId]
	if not grant then
		return Enum.ProductPurchaseDecision.NotProcessedYet
	end
	local ok, granted = pcall(grant, player)
	if ok and granted then
		return Enum.ProductPurchaseDecision.PurchaseGranted
	end
	return Enum.ProductPurchaseDecision.NotProcessedYet
end

-- Your steal logic checks this before allowing a steal
local function isBaseLocked(player: Player): boolean
	return (player:GetAttribute("BaseLockedUntil") or 0) > os.time()
end
```
**Production caveats.** Save `BaseLockedUntil` with your data system so it survives a rejoin (Guide - DataStore Save System). Record `receiptInfo.PurchaseId` with `UpdateAsync` so a receipt that's delivered twice can't grant twice. The official ProcessReceipt sample shows this pattern, and so does Guide - Game Passes and Developer Products Shop.

## Luau illustration 2: open the shop after the 3rd "not enough cash"
*Original example. Verified: `RemoteEvent:FireClient`, `Players.PlayerRemoving`.*

```lua
-- Server: call onNotEnoughCash(player) wherever a cash purchase fails
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local OpenShop = ReplicatedStorage:WaitForChild("OpenShop") -- RemoteEvent

local FAILS_BEFORE_NUDGE = 3
local MAX_NUDGES_PER_SESSION = 2
local fails, nudges = {}, {}

local function onNotEnoughCash(player: Player)
	fails[player] = (fails[player] or 0) + 1
	if fails[player] % FAILS_BEFORE_NUDGE == 0 and (nudges[player] or 0) < MAX_NUDGES_PER_SESSION then
		nudges[player] = (nudges[player] or 0) + 1
		OpenShop:FireClient(player, "NotEnoughCash") -- client opens the shop on the relevant tab
	end
end

Players.PlayerRemoving:Connect(function(player)
	fails[player], nudges[player] = nil, nil
end)

return onNotEnoughCash
```
The cap matters. A shop that pops up every time feels like a scam and hurts retention.

## Stats to watch
Average Robux per paying user, paying conversion rate, 7-day spend days per user, ARPDAU (average revenue per daily active user), and the Monetization tab's per-product revenue. Change one product per hypothesis ([[TizzyRBLX12 - Stats Algorithm and Iteration Loop]]).
