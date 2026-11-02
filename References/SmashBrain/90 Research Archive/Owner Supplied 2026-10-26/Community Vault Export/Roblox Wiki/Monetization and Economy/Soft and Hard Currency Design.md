> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Soft and Hard Currency Design

Most Roblox economies use a soft currency earned by playing and a hard (premium) currency mostly bought with Robux.

- Soft (coins, cash): earned constantly, spent on core upgrades. Main progression driver.
- Hard (gems, diamonds): rare from play, sold in packs via [[Developer Products]], spent on premium items and skips.
- Some free hard currency (quests, [[Daily Login Rewards]]) teaches its value and leads to buying more.
- Keep exchange one-way: hard -> soft is fine, soft -> hard breaks pack sales.
- Many simple games use one currency plus direct Robux purchases; add a second only if it earns its complexity.
- Store balances only on the server ([[Server Authority]]) and save them (DataStoreService).
- Gotcha: printing too much of either causes [[Economy Inflation]].

## Links
[[Monetization and Economy]] [[Currency Sinks and Faucets]] [[Economy Inflation]] [[Economy Balancing]] [[Robux Basics]] [[Server Authority]] [[Simulator Genre]] [[Roblox Wiki]]
