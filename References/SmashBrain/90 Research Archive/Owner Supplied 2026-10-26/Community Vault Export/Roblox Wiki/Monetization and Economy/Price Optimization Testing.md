> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Price Optimization Testing

> [!success] Folded into Managed Pricing
> The 2026-06-15 DevForum recap unified this tool with regional pricing. Use [[Managed Pricing]]. The behavior below is the older separate tester.

Roblox's Creator Dashboard has a price optimization tool that A/B tests developer product prices across players and recommends the best ones.

- Found under the experience's Monetization section; you pick products and Roblox splits players into price groups.
- It measures revenue, not just conversion, and can apply the winning price.
- Your shop UI must read live prices ([[GetProductInfo Live Prices]]), or labels will be wrong for test groups.
- Also run your own tests: different [[Starter Packs]] contents, layout, or bonus % by player segment.
- Run tests long enough to cover weekdays and weekends; avoid testing during events.
- Gotcha: a higher price that lowers [[Payer Conversion Rate]] may still win if [[ARPPU and ARPDAU]] rise.
- Related: [[Regional Pricing]] and [[Managed Pricing]].

## Links
[[Monetization and Economy]] [[Pricing Psychology]] [[GetProductInfo Live Prices]] [[Regional Pricing]] [[Revenue Analytics]] [[Analytics Funnels]] [[Roblox Wiki]]
