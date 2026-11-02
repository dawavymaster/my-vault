> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Avatar Item Prompt

> [!warning] Checked 2026-10-22
> [MarketplaceService](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService). `PromptPurchase` is the single-asset prompt. `PromptBundlePurchase` is the single-bundle prompt. Bulk purchase of avatar items is [[Bulk Purchase]].

`PromptPurchase(player, assetId)` prompts one item by asset id. `equipIfPurchased` defaults to true and is ignored. `currencyType` defaults to `Default` and is ignored. The page says this does not work for a USD Creator Store purchase. Security is `None`. The page requires a server script only when Sale Location is `Experience By Place ID (API Only)`. It does not name a side for any other sale location. The sample calls `PromptPurchase` from a server script.

For a limited, a server prompt asks for original copies until they run out, regardless of price. A client prompt asks for the lowest resale even while originals remain.

`PromptPurchaseFinished(player, assetId, isPurchased)` fires when that prompt closes, including Cancel, and OK on a success or error message. It does not fire for a developer product or a pass. `isPurchased` true means the user pressed OK. False means Cancel or the prompt errored. The same parameter says this might not reflect that the purchase was processed. The page does not call the event a grant.

`PromptBundlePurchase(player, bundleId)` prompts one bundle. The page does not name a side. `PromptBundlePurchaseFinished(player, bundleId, wasPurchased)` fires when that prompt closes. The page says to use `PlayerOwnsBundleAsync` instead of trusting this client-originated event. `wasPurchased` is described as whether the bundle was purchased. The page publishes no price cap on either prompt.

## Links

[[Bulk Purchase]] · MarketplaceService · [[Marketplace Prompt Types]]

Left flagged: `isPurchased` is described as OK versus Cancel or error, and the same sentence says it might not mean the purchase was processed. `wasPurchased` says the bundle was purchased, and the same event says not to trust it.
