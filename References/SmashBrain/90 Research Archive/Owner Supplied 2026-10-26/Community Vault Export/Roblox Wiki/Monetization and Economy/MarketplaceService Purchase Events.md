> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# MarketplaceService Purchase Events

MarketplaceService fires events when a purchase dialog closes; use them for UI and passes, never to grant developer products.

- `PromptGamePassPurchaseFinished(player, gamePassId, wasPurchased)`: listen on the server. There, `wasPurchased` is the final outcome and the ownership cache updates. A LocalScript must not grant from it.
- `PromptPurchaseFinished(player, assetId, isPurchased)`: assets and old asset-id passes only. It does not fire for a current pass or a developer product. `isPurchased` can be true before the purchase has processed. See [[Marketplace Prompt Types]].
- `PromptProductPurchaseFinished(userId, productId, isPurchased)`: dialog closed. Use only for UI. Grant in ProcessReceipt.
- `PromptBundlePurchaseFinished` and `PromptSubscriptionPurchaseFinished` exist for bundles and [[Experience Subscriptions]].
- `Players.PlayerMembershipChanged` fires when someone buys Premium in-game ([[Premium Benefits Design]]).
- Gotcha: "finished with false" means cancelled or failed; don't nag with an immediate re-prompt ([[Purchase Prompt UX]]).
- Log prompt shown vs. finished-true to compute conversion ([[Analytics Funnels]]).

## Links
[[Monetization and Economy]] PromptGamePassPurchase ProcessReceipt [[Developer Products]] [[Purchase Prompt UX]] MarketplaceService [[Analytics Funnels]] [[Roblox Wiki]]
