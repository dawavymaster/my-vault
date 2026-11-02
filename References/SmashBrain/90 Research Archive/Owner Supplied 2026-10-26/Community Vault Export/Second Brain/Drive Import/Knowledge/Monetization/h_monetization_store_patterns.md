> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-monetization
source: "Google Drive folder 'aihivemind' (brain/monetization), imported 2026-10-23, scrubbed"
---
# In-Game Store and Offer Patterns
Skills: [[skill_monetization]] (+ [[skill_ui_gui]], [[skill_game_design]])
Source: `roblox-docs/game-design/monetization-foundations/*`, `contextual-purchases/*`, `subscriptions/*`, `roblox-docs/monetization/earning/Virtual-Items-Odds`, `developer-jumpstart/image19,image45`
- Contextual purchases: sell the item at the moment of need (theme prop prompt inside a dress-up vote, revive offer on death) - converts better than a buried shop.
- Pass cards: big name, price badge top right, icon, one-line benefit ("Bees collect twice as much pollen"), state text ("Already purchased" / "Permanent one-time purchase").
- Starter pack: bundle of items, strikethrough old price next to new price (459 -> 199), shown once early; include a "No thanks" button.
- Bulk tiers: 250 / 600 (+20%) / 1,300 (+30%) / 2,800 (+40%) - bigger packs give bonus %. "5 revives for the price of 4".
- VIP pass/subscription card: list perks with "+" bullets (VIP room, chat tag, 100 bucks), green "Get it now", red "No Thanks".
- Limited-time items with countdown and "Tradable" tag drive urgency; season-pass STORE tab next to Rewards/Missions.
- Random items must show odds on the button ("60% rare, 30% epic, 10% legendary") - Roblox policy.
- Regional pricing: same shop can show lower local prices (199 -> 139) - ~~enable in pass/product settings~~ now set in Creator Hub > Monetization > Managed Pricing (new items on by default; 30-100% of default price). (checked 2026-10, source: https://create.roblox.com/docs/production/monetization/managed-pricing)
- Paid UGC shops: avatar items list with price per row (clothing catalog in-game).
- HSP: sell flashlight skins, extra battery dev product at the moment the light dies, "Ranger VIP" cabin perk.
Related: [[h_roblox_revenue_products]] · [[h_virtual_economy_balancing]] · [[horror_ui_style]]
Used in: hollow_state_pines (not imported) · hsp_config (not imported)
Linked from: [[h_cross_platform_accessible_ui]] · [[j_receipts_passes_subscriptions_api]] · [[k_dev_product_receipts]] · [[n_receipt_gamepass_rules]]
