> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Developer Products

A Developer Product is a Robux item that can be bought again and again: currency packs, revives, skips, boosts, gifts.

- Created in Creator Dashboard > Monetization > Developer Products. Price is 1 to 1,000,000,000 Robux. The icon is at most 512×512, jpg, png, or bmp, and the important art has to sit inside the circle. [Developer products](https://create.roblox.com/docs/production/monetization/developer-products).
- Prompt with `MarketplaceService:PromptProductPurchase(player, productId)`.
- Roblox does not track ownership. You must grant the item yourself in the ProcessReceipt callback and save it.
- Granting in `PromptProductPurchaseFinished` is wrong: it can fire without a real charge and won't retry ([[MarketplaceService Purchase Events]]).
- Also used to back [[Rewarded Video Ads]] rewards and [[Gifting Purchases]].
- Creator gets about 70% ([[Creator Revenue Share]]); prices can be tested with [[Price Optimization Testing]].
- List all products at runtime with `GetDeveloperProductsAsync()` or fetch one with [[GetProductInfo Live Prices]].

```lua
MarketplaceService:PromptProductPurchase(player, COINS_1000)
```

## Links
[[Monetization and Economy]] ProcessReceipt [[Game Passes]] [[Receipt Handling with DataStores]] [[Starter Packs]] MarketplaceService DataStoreService [[Roblox Wiki]]
