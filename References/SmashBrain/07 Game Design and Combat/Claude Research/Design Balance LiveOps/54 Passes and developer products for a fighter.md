---
title: "Passes and developer products for a fighter"
tags: [research, monetization, roblox, passes, developer-products]
date: 2026-10-25
status: research-complete-implementation-false
---
# Passes and developer products for a fighter

**Purpose.** Choose the right Roblox product type for each thing SMASH might sell, and keep every paid item away from combat power.

## Mechanism
- **Passes**: one-time Robux purchase for a permanent privilege (area access, avatar item, permanent perk). Check ownership with `UserOwnsGamePassAsync` on join and grant on the server; prompt with `PromptGamePassPurchase`; handle `PromptGamePassPurchaseFinished`. Roblox does not keep per-user pass purchase history; store it yourself if needed. Passes are always listed in the Roblox Shop. Cross-game pass sales are disabled from 30 May 2026. Passes can be promoted on the Buy Robux page (given free with eligible Robux packages): priced 50-800 R$ if on sale, need a thumbnail, and **cannot grant paid random items**.
- **Developer products**: repeatable purchases (currency, consumables). Handled through `ProcessReceipt`; listing in the Roblox Shop needs correct receipt handling so purchases made outside your UI are granted.
- **Roblox Shop**: a personalised store surface showing passes and listed developer products, ranked by Roblox, reachable from the in-game menu and an optional global Shop button.
- **Personalisation APIs**: `RankProductsAsync` (rate-limited; load once on join) and `RecommendTopProductsAsync` (needs a sale in the last 28 days).
- **Monetization foundations**: items are durable or consumable, and enhancement or expression; describe items truthfully so players know exactly what they buy.

## Application to Smash Universe
| Candidate | Product type | Combat-neutral? |
| --- | --- | --- |
| Credits packs (exists) | Developer product | yes, but Credits buy random packs ([51](51%20Character%20Pack%20paid%20random%20item%20audit.md)) |
| VIP (exists as a concept; owner flagged its UI style) | Pass or subscription ([57](57%20Subscriptions%20and%20VIP%20without%20pay-to-win.md)) | must be cosmetic or convenience only |
| Specific skin | Developer product (durable item in your own save) or Credits | yes |
| Emote or victory pose pack | Pass | yes |
| Season premium track | Pass per season ([56](56%20Season%20pass%20design%20for%20SMASH.md)) | yes if rewards are cosmetic |
| Private server | Roblox setting, not a product ([55](55%20Private%20servers%20priced%20for%20friends.md)) | yes |
| Damage or cooldown boosts | none | **never in PvP** |

Implementation notes already right in SMASH: `ProcessReceipt` stores each PurchaseId in the same atomic save as the Credits and returns NotProcessedYet until saved ([Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md)). Keep that pattern for every product. Prices should be read with `GetProductInfo` rather than hard-coded, so managed pricing works ([59](59%20Managed%20and%20regional%20pricing%20and%20price%20tests.md)).

## Failure checklist
- [ ] A pass grants combat stats.
- [ ] Pass ownership checked only on the client.
- [ ] A promoted pass grants a pack (random item, not allowed).
- [ ] Hard-coded Robux prices in UI.
- [ ] Developer products listed in the Roblox Shop while `ProcessReceipt` misses some ids.

## Sources
- Roblox, Passes: https://create.roblox.com/docs/production/monetization/passes. Read in full.
- Roblox, Shop: https://create.roblox.com/docs/production/monetization/shop. Read in full.
- Roblox, Developer products: https://create.roblox.com/docs/production/monetization/developer-products (downloaded; sections on selling and receipts skimmed).
- Roblox, Monetization foundations: https://create.roblox.com/docs/production/game-design/monetization-foundations. Read in full.
- Local: [Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md), [Product type follows the promised entitlement](../../Development%20Studies/Economy%20and%20progression/Product%20type%20follows%20the%20promised%20entitlement.md), [Purchase pending is not purchase failure](../../Development%20Studies/Economy%20and%20progression/Purchase%20pending%20is%20not%20purchase%20failure.md).

## Evidence limits
SMASH's current VIP implementation was not read. Developer products page only skimmed.

## Next exercise
List every Robux touchpoint in SMASH's UI (shop row, VIP, packs) with its product type and whether its price is read dynamically.

Related: [Track L index](INDEX.md) · [46 DevEx](46%20DevEx%20earned%20Robux%20and%20revenue%20planning.md) · [57 VIP](57%20Subscriptions%20and%20VIP%20without%20pay-to-win.md) · [60 Dark patterns](60%20Dark%20patterns%20to%20refuse.md)
