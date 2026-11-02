> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-monetization
source: "Google Drive folder 'aihivemind' (brain/monetization), imported 2026-10-23, scrubbed"
---
# Roblox Revenue Products and Payouts
Skills: [[skill_monetization]] (+ [[skill_analytics]], [[skill_roblox_api]])
Source: `roblox-docs/monetization/*`, `roblox-docs/creator-dashboard/Group-Payouts-*`, `developer-jumpstart/image10,image11`
- Products: Passes (one-time perk), Developer Products (repeatable consumables), Subscriptions (monthly, e.g. $2.99/$4.99/$7.99), Avatar Items, Paid Access (Robux to enter), Commerce Products (real-world goods, COM- id).
- Pass/badge icons are trimmed to a circle: keep art and text inside the center circle or it gets cut.
- Subscriptions: create in Creator Hub > Monetization > Subscriptions, upload 512x512 image, Activate, copy EXP- id for code; renewals pay each month (shown as Subscription Payouts).
- Immersive Ads: insert Image Ad (16:9 billboard) or Portal Ad (door to another game) from Toolbox; keep in open view, not hidden, or it stays Inactive/Invalid. Pays as Immersive Ad Payouts.
- Rewarded video ads: opt in under Monetization; option "Limit ads for likely spenders" protects buyers. Opportunity calculator estimates earnings from daily views per user.
- Price Optimization: pick products, Roblox runs price tests, then applies recommended prices. Since 2026-06 this is part of Managed Pricing with regional pricing. (checked 2026-10, source: https://create.roblox.com/docs/production/monetization/managed-pricing)
- Revenue splits: clothing/accessory sale = creator 30%, platform 30%, affiliate 40% when sold in your game. STALE? ~~Developers get ~67% share of in-game Robux on average.~~ (no current source; passes and dev products pay 70%).
- Engagement payouts: Premium players' playtime earns Robux; show Premium upsell modal for Premium-only benefits.
- DevEx: cash out earned Robux (min 30,000) after registering in DevEx portal.
- Group payouts: one-time or recurring % splits to members per experience; configure group vs per-experience splits.
Related: [[h_monetization_store_patterns]] · [[h_analytics_dashboards_metrics]] · [[h_creator_hub_assets_groups]]
Used in: hsp_config (not imported)
Linked from: [[j_receipts_passes_subscriptions_api]] · [[k_dev_product_receipts]] · [[n_receipt_gamepass_rules]]
