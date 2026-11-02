> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Economy Balancing

Balancing tunes income rates and costs so progress feels steady, purchases feel meaningful, and the economy doesn't inflate.

- Start from time: "upgrade 10 should take about 15 minutes of play", then derive costs from income per minute.
- Use a cost curve like `base * growth^level` (growth around 1.1-1.5) and income that grows slower.
- Keep balance numbers in one [[ModuleScripts|ModuleScript]] config so tuning is one edit.
- Simulate in a spreadsheet or script before shipping big changes.
- Paid boosts should save time (maybe 2x), not skip the whole game ([[Boosts and Time Savers]]).
- Watch real data: time to milestones, stuck points, currency held ([[Analytics Funnels]]).
- Pair with [[Progression Pacing]] from game design.

## Links
[[Monetization and Economy]] [[Currency Sinks and Faucets]] [[Economy Inflation]] [[Soft and Hard Currency Design]] [[Progression Pacing]] [[ModuleScripts]] [[Analytics Funnels]] [[Roblox Wiki]]
