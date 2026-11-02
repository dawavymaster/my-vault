> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Monetization Systems

Every way a Roblox game earns in 2026, how to build each one safely, and how to price for kids. Checked 2026-10-02.

This game's real prices and IDs live in Monetization. Rules the owner set live in Design Rules. Payouts and cash-out are in [[Business and DevEx]]. Legal limits (odds, PolicyService) are in [[Policies, Safety and Age Ratings]].

## The money map (2026)
| Source | What it is | Who pays | Status |
|---|---|---|---|
| Passes | One-time Robux buy, permanent perk | Player | Main earner |
| Developer products | Repeatable buys (boosts, currency, spins, eggs) | Player | Main earner |
| Experience subscriptions | Monthly perk, Robux or local currency | Player | Live |
| Creator Rewards | 5 Robux per Active Spender who plays 10+ min in a day | Roblox | Live since 2025-07-24 (replaced Premium/engagement payouts) |
| Roblox Plus sign-up bonus | 250 Robux/month for 3 months per Plus sign-up from your game | Roblox | Live since 2026-04-30 |
| Rewarded video ads | Player watches an ad, gets a product | Advertiser | Live, 13+ viewers only |
| Avatar item sales in-game | Sell catalog items in your game | Player | Live, 40% to game owner |
| Private servers | Monthly Robux per server | Player | Live; Plus subscribers can earn you up to 100 Robux each |
| Brand integrations | Paid placements in your game | Brand | Rev share to Roblox from Jan 2027 |

- **Premium Payouts are gone.** Engagement-Based Payouts were replaced by **Creator Rewards** on 2025-07-24. Premium itself closed to new sign-ups on 2026-04-30 (replaced by Roblox Plus). Old notes that say "Roblox pays Premium payouts" are out of date.
- **Roblox Plus discounts (10%, then 20%) do not cut your pay.** Roblox covers the discount; you earn the full price.

## Passes
- Use for permanent perks: VIP, 2x Speed, Auto Rebirth, bigger bags, exclusive fighters.
- Price 1 to 1 billion Robux. You get about **70%** (Roblox keeps ~30%).
- Since 2026-05-29 passes and products **cannot be sold from another game** (cross-game sales are off). Donation games must use the Transfers API.
- **Free trials for passes** (Roblox roadmap, "Late 2026"): players can try a pass for one full session. Not live as of this check - unverified how it will be switched on. When it lands: test that perks turn off cleanly after the session.
- **Passes and products on Home** (roadmap, "Late 2026"): Roblox will show your items on Home, in search and after Robux purchases. So every pass needs a clear icon (512x512), short honest name and a one-line description that makes sense outside the game.

Check ownership once on join, cache it, and update on purchase:
```lua
local MarketplaceService = game:GetService("MarketplaceService")
local Players = game:GetService("Players")

local VIP_PASS = 2005196300
local owns: {[Player]: {[number]: boolean}} = {}

local function hasPass(player: Player, passId: number): boolean
	local cache = owns[player]
	if cache and cache[passId] ~= nil then
		return cache[passId]
	end
	local ok, result = pcall(MarketplaceService.UserOwnsGamePassAsync, MarketplaceService, player.UserId, passId)
	local value = ok and result == true
	if ok and cache then
		cache[passId] = value -- only cache real answers; retry later on error
	end
	return value
end

Players.PlayerAdded:Connect(function(player)
	owns[player] = {}
	hasPass(player, VIP_PASS)
end)
Players.PlayerRemoving:Connect(function(player)
	owns[player] = nil
end)

MarketplaceService.PromptGamePassPurchaseFinished:Connect(function(player, passId, purchased)
	if purchased and owns[player] then
		owns[player][passId] = true
		-- grant the perk now, don't wait for rejoin
	end
end)
```
- Always check on the **server**. Never trust a client "I own it".
- Don't cache `false` after a failed call, or a buyer can lose their perk for the whole session.

## Developer products and ProcessReceipt
Rules that matter (from the Roblox docs):
- **One** `MarketplaceService.ProcessReceipt` per place, set by **one server script**. A second assignment silently replaces the first.
- Return `PurchaseGranted` **only after** the item is granted **and saved**.
- On any failure return `NotProcessedYet`. Roblox retries when the player joins again (and on other triggers). Never return `PurchaseGranted` "to be safe".
- Receipts can arrive **more than once**. Store `PurchaseId` in the player's save and skip ones already granted (idempotency).
- Do **not** grant from `PromptProductPurchaseFinished`. It is only for UI.
- `receiptInfo.CurrencySpent` is what they really paid (can differ with managed pricing). Use it for analytics, not for deciding what to grant.

```lua
local MarketplaceService = game:GetService("MarketplaceService")
local Players = game:GetService("Players")
local Data = require(script.Parent.Data) -- your session-locked profile module

local grants: {[number]: (Player, any) -> ()} = {
	[3715925911] = function(player, profile) profile.Spins += 1 end, -- Lucky Spin x1
}

MarketplaceService.ProcessReceipt = function(receipt)
	local player = Players:GetPlayerByUserId(receipt.PlayerId)
	if not player then
		return Enum.ProductPurchaseDecision.NotProcessedYet
	end
	local profile = Data.get(player)
	local grant = grants[receipt.ProductId]
	if not profile or not grant then
		return Enum.ProductPurchaseDecision.NotProcessedYet
	end

	profile.Receipts = profile.Receipts or {}
	if profile.Receipts[receipt.PurchaseId] then
		return Enum.ProductPurchaseDecision.PurchaseGranted -- already given
	end

	local ok, err = pcall(grant, player, profile)
	if not ok then
		warn("Receipt failed", receipt.ProductId, err)
		return Enum.ProductPurchaseDecision.NotProcessedYet
	end
	profile.Receipts[receipt.PurchaseId] = os.time()
	if not Data.saveNow(player) then -- must succeed before we confirm
		return Enum.ProductPurchaseDecision.NotProcessedYet
	end
	return Enum.ProductPurchaseDecision.PurchaseGranted
end
```
- Keep the receipt list small: drop entries older than ~30-60 days, or keep the last ~100.
- If a product spawns something in the world (a boss skip), still save a flag so a retry doesn't double it.
- Data safety details: [[Data and Saving]]. Exploit rules: [[Security and Anti-Exploit]].

## Experience subscriptions
- Monthly perks that end when payment stops. Players can own several of your subscriptions at once.
- **Robux subscriptions** (2026): min 49 Robux, all platforms, regional pricing on by default, ~70% to you, ~5-day hold, not refundable.
- **Local currency subscriptions**: fixed tiers $2.99-$14.99, web/App Store/Google Play only, need ID or phone verified creator, 30-day hold, refundable for 30 days.
- APIs: `MarketplaceService:PromptSubscriptionPurchase`, `GetUserSubscriptionStatusAsync`, `Players.UserSubscriptionStatusChanged`.
- Check `PolicyService` `IsEligibleToPurchaseSubscription` before showing the button.
- Rules: same perks on every platform, honor the full term, no extra hoops after buying.
- Good fits: daily bonus chest, +X% wins, monthly exclusive pet. Bad fit: anything a pass already sells forever.

## Roblox Plus prompt
- `MarketplaceService:PromptRobloxSubscriptionPurchase` (Plus) pays the game **250 Robux a month for the first 3 months** of each new subscriber (up to 750).
- Plus replaced Premium for new players. Existing Premium members keep Premium. `player.MembershipType == Enum.MembershipType.Premium` still works for old members; ~~a Plus check API is unverified - check the docs before building Plus-only perks.~~ Plus check is `Player.HasRobloxSubscription` (server), or `MarketplaceService:GetRobloxSubscriptionDetailsAsync`. (checked 2026-10, source: https://create.roblox.com/docs/production/monetization/roblox-plus)
- Small in-game perk for subscribers (e.g. +10%) is fine. Don't nag kids to subscribe.

## Ads
- **Rewarded video** (`AdService`): player presses a button, watches up to ~30 s, gets a developer product through `ProcessReceipt`.
  - Creator must be 13+, ID verified, 2-step on. Game must be public, have **2,000+ unique visitors a month** and an approved Maturity questionnaire.
  - Only **13+ players** can see them. Under-13 players never get rewarded ads (policy since 2026-05-04).
  - Reward = a non-random developer product worth about 3-10 Robux. No Robux, no eggs/spins, no random items.
  - Must be player-started, clearly labeled, never a progress gate, never covering the screen without consent.
  - Flow: `GetAdAvailabilityNowAsync` -> `CreateAdRewardFromDevProductId` -> `ShowRewardedVideoAdAsync` (server only).
  - Coming Q4 2026: Studio plug-in templates, pre-game rewarded video surface, multi-reward rotation. Not live yet - unverified.
- **Immersive ads** (billboards/portals in your map): check `AreAdsAllowed` from PolicyService. Small earner for small games.
- **Brand integrations**: must be registered in Ads Manager with the standard ad label (since 2026-05-04). No outside ad SDKs.
- "Pre-roll ads": no Roblox docs for a creator-controlled pre-roll format. The only thing close is the planned pre-game rewarded video surface. Treat as unverified.

## Selling avatar items (commerce)
- Sell catalog items in-game with `MarketplaceService:PromptPurchase` or the Avatar Inspect Menu / AvatarEditorService.
- Split: item creator 30%, **game owner 40%**, Roblox 30%. If you make the item and sell it in your own game, you get both shares.
- `IsEligibleToPurchaseCommerceProduct` (PolicyService) gates physical "commerce products". Rare for simulators.
- UGC items need the UGC program and upload fees. Skip until the game has steady traffic.

## Managed pricing
- Since 2026-06 **Managed Pricing** joins Regional Pricing and Price Optimization. It auto-tests prices and sets cheaper prices in poorer regions.
- **New passes and products are enrolled by default.** Turn it off per item or in bulk.
- Roblox reports +4-10% Robux spend on average for games using regional prices.
- Turn it **off** for any item whose price is printed in your UI (button labels, "Only 4!" hooks), or the button will lie. Better: read the real price with `MarketplaceService:GetProductInfo(id, Enum.InfoType.Product).PriceInRobux` and show that.
- This game: power boosts and Auto Rebirth are off so buttons match (Monetization).

## Price points kids buy
- Most kid purchases are **under 100 Robux**. 25-80 Robux is the sweet spot for a first buy.
- Robux pack sizes kids own: 80, 400, 800, 1,700, 4,500. Price so a full pack buys something good (e.g. 399, 799), and so 80 Robux buys a hook.
- Passes that sell well in simulators: 2x speed/power (29-99), VIP (149-299), auto-train/auto-rebirth (99-199), bigger storage (49-199), exclusive pet/fighter (199-599).
- Products: tiny hooks 4-19, boosts 25-60, currency packs 18-200, egg/spin bundles 19/79/199-ish.

## Pricing rules we use
- **Cheap hooks first** (copied from the reference game): +2x Power for 4, 2x Wins for 49, Starter Pack 19. One cheap yes makes the next buy easier.
- **Bundles always a bit cheaper per item**, about 10-17% per step, so buying small ones repeatedly never beats a big one - but not so cheap that small packs look pointless. Check: per-item price strictly falls as size grows.
- **Anchoring**: show the big pack next to the small one; show "was 199" only if it really was.
- **Starter pack**: one-time, shown after the first win, best value in the game.
- **Limited stock** (Golden Emperor, 100 stock): only if the stock is real and tracked server-side.
- **Best value tag** on the middle-or-largest bundle.
- **VIP pass**: one clear bundle of perks (+50% power & wins, chat tag) at 199.
- **Spin wheel packs**: 1 / 5 / 15 at 19 / 79 / 199, plus one free spin a day. Paid spins = paid random items: odds must be shown **before** purchase (see [[Policies, Safety and Age Ratings]]).

## What NOT to do
- Pay-to-win walls: a stage you can't pass without paying. Kids quit, ratings drop.
- Fake timers, fake "50% off", fake stock counts. Roblox calls these dark patterns and moderates them.
- Hiding odds, or showing odds only after buying.
- Selling Robux-random items to players where `ArePaidRandomItemsRestricted` is true.
- Prompting a purchase without a tap (auto-popups that open the Robux prompt).
- Pop-ups every 30 seconds. One offer at a good moment beats ten.
- Gating rewarded ads or notifications as a requirement to progress.
- Products that give random Robux-value items as ad rewards.

## Timing (week-1 players)
- Minute 0-3: no shop pop-ups. Let them play.
- First win / first egg: show the Starter Pack once.
- After first death in a boss: offer Revive (cheap) - it's the moment they want it.
- After first rebirth: show Auto Rebirth.
- Day 2-7: daily free spin and notifications bring them back; the shop sells to returners.
- Most revenue comes from the 1-5% who pay. Build for them without punishing the 95% who don't.

## Metrics
| Metric | Meaning | Rough healthy range (small sims, unverified benchmarks) |
|---|---|---|
| Payer conversion | payers / DAU | 0.5-3% |
| ARPDAU | Robux / DAU | 1-5 Robux |
| ARPPU | Robux / payer | 100-400 Robux |
| First-purchase time | minutes until first buy | under 30 min for buyers |
| Store funnel | opened shop -> prompt -> bought | look for the biggest drop |
- Use Creator Hub > Monetization and the Purchase/Store funnels (Analytics Guide).
- Log `CurrencySpent` and product id with `AnalyticsService:LogEconomyEvent`.

## Testing purchases in Studio
- Prompts in Studio are **free test purchases**. `ProcessReceipt` and `PromptGamePassPurchaseFinished` fire like real ones.
- `UserOwnsGamePassAsync` returns false in Studio after a test pass buy - your cache must flip to true on the finished event.
- Test: buy twice fast, buy then leave, buy with DataStore off (expect NotProcessedYet), Player Emulator with a restricted region (paid random items hidden).
- This game: `Purchases.register(key, id, grant)`; Studio grants free when id is 0 ([[Scripting and Architecture]]).

## Checklist
- [ ] One ProcessReceipt, server only, idempotent by PurchaseId, saves before PurchaseGranted.
- [ ] Every pass checked server-side, cached, granted live on purchase.
- [ ] Every price shown in UI matches the real price (managed pricing off, or read live price).
- [ ] Every paid random item (eggs, spins, crates - and anything bought with a Robux-buyable currency) shows all odds in % before buying, with a "Details"/"Info" word.
- [ ] `ArePaidRandomItemsRestricted` checked; restricted players get a non-random option.
- [ ] Bundles cheaper per item at every step.
- [ ] Cheap hook (under 20 Robux) visible early.
- [ ] Starter pack shown once at a good moment.
- [ ] No fake timers, fake discounts, or pay walls.
- [ ] Pass icons/descriptions make sense on Home (late 2026).
- [ ] Rewarded ad rewards are non-random dev products worth 3-10 Robux.
- [ ] Tested every product in Studio, including failure paths.

## Mistakes we've made / common mistakes
- Thinking Premium Payouts still exist (gone since 2025-07; Premium closed 2026-04).
- Managed pricing on while the button says "4" - player sees a different price.
- Two scripts setting ProcessReceipt; one product silently never grants.
- Returning PurchaseGranted before the save finished, then losing the item on a crash.
- Caching `false` after a failed `UserOwnsGamePassAsync`.
- Showing odds on the wheel but not for paid eggs bought with a currency you can buy with Robux.
- Bundles priced so 3 small buys beat 1 big one.
- Pop-up offers in the first minutes.
- See Lessons Learned.

## Sources
- [Developer products (ProcessReceipt)](https://create.roblox.com/docs/production/monetization/developer-products)
- [Passes](https://create.roblox.com/docs/production/monetization/passes)
- [Subscriptions](https://create.roblox.com/docs/production/monetization/subscriptions)
- [Rewarded video ads](https://create.roblox.com/docs/production/promotion/rewarded-video-ads)
- [AdService](https://create.roblox.com/docs/reference/engine/classes/AdService)
- [Paid random items policy](https://create.roblox.com/docs/production/monetization/virtual-items)
- [Regional pricing](https://create.roblox.com/docs/production/monetization/regional-pricing)
- [Managed Pricing announcement](https://devforum.roblox.com/t/managed-pricing-one-system-for-better-pricing-and-earnings-growth/4684738)
- [Introducing Creator Rewards](https://devforum.roblox.com/t/introducing-creator-rewards-earn-more-by-growing-the-community/3777628)
- [Introducing Roblox Plus](https://about.roblox.com/newsroom/2026/04/introducing-roblox-plus-subscription)
- [Disabling cross-game sales / Transfers API](https://devforum.roblox.com/t/disabling-cross-game-sales-of-passes-and-dev-products-and-introducing-the-transfers-api/4618396)
- [Creator Roadmap 2026: Fall Update](https://devforum.roblox.com/t/creator-roadmap-2026-fall-update/4880208)
- [New Advertising Policies & Standards](https://devforum.roblox.com/t/new-advertising-policies-standards/4527365)
- [Marketplace fees and commissions](https://create.roblox.com/docs/marketplace/marketplace-fees-and-commissions)
- [Rewarded video for all ads-eligible creators](https://devforum.roblox.com/t/rewarded-video-ads-are-now-available-to-all-ads-eligible-creators/4063278)
