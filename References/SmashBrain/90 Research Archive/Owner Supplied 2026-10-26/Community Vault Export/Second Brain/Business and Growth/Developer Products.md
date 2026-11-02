> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [business-growth, type/monetization]
---
# Developer Products

**Summary:** A developer product is something a player can buy **many times**, like currency, ammo, potions, or boosts. Each purchase **must** be granted through the `ProcessReceipt` callback on the server. ([Developer Products docs](https://create.roblox.com/docs/production/monetization/developer-products), checked 2026-10-23)

## Key facts (verified)
- **Price range:** minimum **1 Robux**, maximum **1 billion Robux**. ([Developer Products docs](https://create.roblox.com/docs/production/monetization/developer-products), checked 2026-10-23)
- **Revenue split:** creator gets **70%** of Robux spent and Roblox keeps a **30%** marketplace fee. ([How do I make money?](https://create.roblox.com/docs/get-started/monetization), checked 2026-10-23)
- **Icon:** max 512×512, circular crop, .jpg/.png/.bmp. ([Developer Products docs](https://create.roblox.com/docs/production/monetization/developer-products), checked 2026-10-23)
- **Cross-game dev product sales** are disabled starting **May 30, 2026**. ([Developer Products docs](https://create.roblox.com/docs/production/monetization/developer-products), checked 2026-10-23)
- `receiptInfo` includes the exact Robux paid, even during price tests. ([Developer Products docs](https://create.roblox.com/docs/production/monetization/developer-products), checked 2026-10-23)

## How to create one
1. Publish the game.
2. Creations, then your game, then **Monetization > Developer Products > Create developer product**.
3. Add an icon, name, description, and category. Set the price and save.
4. Copy the ID: hover, click ⋯, then **Copy Asset ID**.

## ProcessReceipt checklist (the part that loses money if it's wrong)
- [ ] Set `MarketplaceService.ProcessReceipt` in **one** server Script in ServerScriptService. Only one callback is allowed.
- [ ] Look up the handler by `receiptInfo.ProductId` and find the player by `receiptInfo.PlayerId`.
- [ ] Grant the item **and save it** before returning `Enum.ProductPurchaseDecision.PurchaseGranted`.
- [ ] If the player left, the handler errored, or the save failed, return `NotProcessedYet`. Roblox retries the next time they join.
- [ ] **Never** grant from `PromptProductPurchaseFinished`. The docs say explicitly to use ProcessReceipt instead.
- [ ] Make grants idempotent (store handled `PurchaseId`s) so a retry doesn't grant the item twice. See Guide - ProfileStore Save System and Guide - Game Passes and Developer Products Shop.

## Selling outside your game
1. Go to **Monetization > Shop** and mark the product **Listed**.
2. Roblox checks your ProcessReceipt implementation on an ongoing basis. A flagged product disappears from outside surfaces until you fix it, republish, and click **Mark as fixed**. In-game sales keep working while it's flagged.

## Personalized store
- `RankProductsAsync(list)` returns your products in a personalized order. It has a strict rate limit, so call it once at join.
- `RecommendTopProductsAsync(types)` needs at least one sale in the last 28 days, or it returns an empty list.
- Call both inside `task.spawn` + `pcall` so a slow response doesn't freeze the UI.

## Related
- Game Passes · [[Subscriptions]] · [[Analytics and Retention Metrics]] · [[Business and Growth Home]]
- Drive Import: k_dev_product_receipts, n_receipt_gamepass_rules

## Sources
- [Developer Products, Creator Hub docs](https://create.roblox.com/docs/production/monetization/developer-products), checked 2026-10-23
- [How do I make money?](https://create.roblox.com/docs/get-started/monetization), checked 2026-10-23
