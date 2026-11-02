> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-game-design
source: "Google Drive folder 'aihivemind' (brain/game_design), imported 2026-10-23, scrubbed"
---
# Virtual Economy Balancing (Sources, Sinks, Expected Value)
Skills: [[skill_game_design]] (+ [[skill_progression_economy]], [[skill_analytics]])
Source: `roblox-docs/game-design/balancing-virtual-economies/*`, `roblox-docs/analytics/event-types/*`
- Model every reward as a table: item, value, chance per attempt, expected value (EV = value x chance). Sum EV = average income per action.
- Example: fishing 10/20/30 gold at 70/20/10% = EV 14 gold per cast. Multiply by attempts per day to get daily gold printed.
- Event days break balance: adding a 100,000-gold "Golden Salmon" at 0.1% raised EV from 14 to ~114 per cast and daily gold from 14k to 11.4M. Always recompute EV before adding rare jackpots.
- Plot "gold earned" vs "gold spent" per day. Healthy = two lines rise together. If earned shoots above spent, add sinks (upgrades, consumables, rebirth costs) or shrink the jackpot.
- Track with Economy events (AnalyticsService:LogEconomyEvent): every source (quest reward, sell) and sink (shop buy, upgrade) with item SKU + transaction type.
- Watch dashboards: Average Wallet Balance (inflation sign if steadily climbing), Top Sources/Sinks, Total Sources vs Sinks per day.
- XP curve: exponential (each level costs more, ~2800 XP at level 10 in the example) keeps early levels fast and later ones meaningful.
- HSP idea: scrap/supplies found in forest = sources; crafting, repairs, flashlight batteries = sinks. Keep battery drain a steady sink.
Related: [[h_quest_onboarding_design]] · [[h_analytics_dashboards_metrics]] · [[h_monetization_store_patterns]]
Linked from: [[h_configs_experiments]] · [[j_analytics_event_api_limits]] · [[k_profilestore_player_data]] · [[m_chassis_engine_tune_model]] · [[m_datastore2_backups_utils]] · [[n_datastore_rules_gotchas]]
