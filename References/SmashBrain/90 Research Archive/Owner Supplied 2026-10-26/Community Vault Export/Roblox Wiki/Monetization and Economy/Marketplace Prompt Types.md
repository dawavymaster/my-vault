> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Marketplace Prompt Types

> [!success] Checked 2026-10-22
> [MarketplaceService](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService).

Three prompts, three ids:

- `PromptGamePassPurchase(player, gamePassId)` sells a current pass. The id is not the asset id and not a developer-product id. The parameter text still says it is the `TargetId` from `GetProductInfo` when `InfoType` is `GamePass`. That method is marked deprecated on the same page, superseded by `GetProductInfoAsync`, which also returns `TargetId`. See PromptGamePassPurchase and [[GetProductInfo Live Prices]].
- `PromptProductPurchase(player, productId)` sells a developer product. Grant from ProcessReceipt, not the finished event. See PromptProductPurchase.
- `PromptPurchase(player, assetId)` sells an asset, such as gear or a catalog item. It does not sell a current pass, a developer product, or a USD Creator Store item. `equipIfPurchased` and `currencyType` are ignored. `PromptPurchaseFinished` does not fire for a pass or a developer product, and `isPurchased` can be true before the purchase has actually processed.

If the asset's sale location is Experience By Place ID (API Only), call `PromptPurchase` from a server script. For a limited, a server prompt asks for original copies until they run out. A client prompt asks for the lowest resale even while originals remain.

An old asset-id pass still uses `PromptPurchase`. A current pass does not. See [[GamePassService]].

## Links
PromptGamePassPurchase · PromptProductPurchase · [[GamePassService]] · [[MarketplaceService Purchase Events]] · [[UGC Items and Limiteds]] · [[Monetization and Economy]]
