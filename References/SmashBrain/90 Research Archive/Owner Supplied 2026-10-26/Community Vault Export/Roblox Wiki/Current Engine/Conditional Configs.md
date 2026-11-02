> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Conditional Configs

> [!success] Released
> Checked 2026-10-22. [Experience configs](https://create.roblox.com/docs/production/configs).

A conditional config returns a different value for players who match a rule. Read it with `GetConfigForPlayerAsync`. `GetConfigAsync` ignores targeting.

Three parts:

- A rule, such as "active payers in their first 30 days."
- A global order. Roblox walks rules top to bottom and uses the first match. The order is not per key.
- A value for that condition. Everyone else gets the key's default. The value's type must match the default.

Attributes you can target, same definitions as analytics filters: country, language, new vs returning, source, when the user first played, in-experience payer status, in-experience activity, weekly engagement, platform spender status, platform activity. Several of those are calculated daily, so a player does not change bucket in the same minute they pay.

Limits: 100 conditions per experience, 20 conditions on one key.

Use this for a gentler first session or a regional event. Do not use it to hide a worse price from one country by hand. Pricing belongs to [[Managed Pricing]]. Do not use it to show different paid-random odds to different players. Odds disclosures have to match what the server rolls. See [[Paid Random Items Policy]].

## Links
[[ConfigService]] · [[Config Limits]] · [[Experience Experiments AB Testing]] · [[Managed Pricing]] · [[Current Engine]]
