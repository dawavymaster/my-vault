> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Experience Experiments AB Testing

A/B testing splits players into groups that see different versions (price, tutorial, reward) and compares results. Roblox offers experiments in Creator Hub plus thumbnail tests; you can also roll your own.

- **Built-in options**:
  - [[Thumbnail AB Testing]] for store page art.
  - Creator Hub experiments with Experience Configs (`ConfigService`, rolled out 2025) to serve config values per group without republishing. Check the current docs for status.
- **DIY**: assign variant by `player.UserId % 2`, keep it stable, tag events with [[Analytics Custom Fields]].

```lua
local variant = (player.UserId % 2 == 0) and "A" or "B"
player:SetAttribute("Variant", variant)
```

- **Measure**: D1 ([[Retention Metrics]]), funnel steps ([[Analytics Funnels]]), [[ARPDAU ARPPU and Payer Conversion]].
- **Gotchas**: test one change at a time; run long enough (a full week covers weekday swings); don't peek and stop early. Pricing tests must still follow [[Roblox Terms of Use]] (same item, clear price).

## Links
[[Analytics and Growth]] | [[Cohort Analysis]] | [[Analytics Custom Fields]] | [[Thumbnail AB Testing]] | [[Pricing Psychology]] | [[Roblox Wiki]]
