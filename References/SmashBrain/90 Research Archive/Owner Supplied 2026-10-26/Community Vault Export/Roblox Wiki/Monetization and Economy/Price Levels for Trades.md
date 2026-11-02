> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Price Levels for Trades

> [!success] Checked 2026-10-22
> [Regional pricing](https://create.roblox.com/docs/production/monetization/regional-pricing).

Managed prices never go above your default, and they never drop more than 70% below it. A 100 Robux default can show as 30 to 100. The price follows economic location, which can differ from the account country. If Roblox cannot place them, they see the default.

`MarketplaceService:GetUsersPriceLevelsAsync({userIds})` returns `PriceLevelInfo` rows: `UserId` and `PriceLevel`. The level is 1 to 1000. **1000** is the full global price. **500** means they are expected to pay about half.

Call it when the player joins. Do not keep the number after the session. Levels change, and a saved level is how a gift or a trade gets abused.

The page's own examples:

- A gift is allowed when the sender's level is greater than or equal to the recipient's.
- A trade is allowed only when the two levels match.

If the call fails, do not treat the players as the same level. Enabling Managed Pricing on a developer product asks you to implement this before you turn it on. Passes are on Managed Pricing by default. Robux subscriptions cannot turn it off. Local-currency subscriptions do not use it.

Show the live price with [[GetProductInfo Live Prices]] or `GetDeveloperProductsAsync`. The Dynamic Price Check tool, under the product or pass menu, pins a fake price or a fake location for up to five test accounts so you can see a hard-coded label.

## Links
[[Managed Pricing]] · [[Gifting Purchases]] · [[Trading Economies and Scams]] · [[Developer Products]] · [[GetProductInfo Live Prices]] · [[Monetization and Economy]]
