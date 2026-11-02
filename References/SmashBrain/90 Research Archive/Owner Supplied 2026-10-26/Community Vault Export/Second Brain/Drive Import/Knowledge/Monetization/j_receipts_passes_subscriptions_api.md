> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-monetization
source: "Google Drive folder 'aihivemind' (brain/monetization), imported 2026-10-23, scrubbed"
---
# Receipts, Passes, Subscriptions and Regional Pricing (API rules)
Skills: [[skill_monetization]] (+ [[skill_scripting_luau]] [[skill_progression_economy]])
Source: `creator-docs/content/en-us/production/monetization/{developer-products,passes,subscriptions,regional-pricing,price-optimization}.md`
- Developer products (repeatable): grant ONLY in MarketplaceService.ProcessReceipt (one server Script); return PurchaseGranted after save, NotProcessedYet on any failure so Roblox retries.
- PromptProductPurchaseFinished does not mean paid; never grant from it.
- Products can be bought outside the game (Store tab); Roblox audits ProcessReceipt and hides broken Listed products, banner in Creator Hub > Monetization > Shop.
- Passes (one-time): check UserOwnsGamePassAsync on join (pcall) + grant on PromptGamePassPurchaseFinished on server; must be Listed to sell outside game.
- Subscriptions: auto-renew; Robux price >= 49 or local tiers 2.99/4.99/7.99/9.99/14.99 USD; no mutually exclusive tiers; regional pricing forced on for Robux subs; honor benefits full term.
- Regional pricing: price shown can be up to 70% lower, never higher; never hard-code prices in UI - read GetProductInfoAsync; do not cache user price levels across sessions.
- RankProductsAsync / RecommendTopProductsAsync: strict rate limit, call once on join; empty if no sales in 28 days.
- Price optimization tests need large volume (~60k transactions) to be meaningful.
Related: [[h_roblox_revenue_products]] · [[h_monetization_store_patterns]] · [[j_datastore_limits_session_locking]]
