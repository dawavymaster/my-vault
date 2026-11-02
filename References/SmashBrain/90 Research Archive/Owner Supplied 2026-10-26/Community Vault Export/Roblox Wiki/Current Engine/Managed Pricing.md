> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Managed Pricing

> [!success] Released
> Announced in the 2026-06-15 DevForum weekly recap. [Weekly recap](https://devforum.roblox.com/t/weekly-recap-june-15-june-18-2026/4691531).

One monetization switch that replaces running [[Regional Pricing]] and [[Price Optimization Testing]] as separate systems. Roblox runs price tests for you and keeps prices competitive by region. Opt in or out per item at Creator Hub > Monetization > Managed Pricing.

- Items already on regional pricing moved over. No migration step.
- You can leave any item out.
- Always display the price `MarketplaceService` returns for that player. A hard-coded "99" is wrong once the price can move. See [[GetProductInfo Live Prices]].
- A regional price never goes above your default and never drops more than 70% below it. Gifts and trades need [[Price Levels for Trades]].
- ~~Passes are on this by default. Developer products are opt-in.~~ New games and newly created passes and developer products are enrolled by default. Existing games do a one-time opt-in, and must fix hard-coded prices first. Any item can be opted out. Subscriptions, private servers and developer servers are regionalized automatically. (checked 2026-10, source: https://create.roblox.com/docs/production/monetization/managed-pricing) Still true: Robux subscriptions cannot turn it off. Local-currency subscriptions are not on it. See [[Subscriptions 2026]].
- This does not change the rule that the server grants the purchase from the receipt, not from the price the client claims.

## Links
[[Regional Pricing]] · [[Price Optimization Testing]] · [[GetProductInfo Live Prices]] · [[Developer Products]] · [[Game Passes]] · [[Current Engine]]
