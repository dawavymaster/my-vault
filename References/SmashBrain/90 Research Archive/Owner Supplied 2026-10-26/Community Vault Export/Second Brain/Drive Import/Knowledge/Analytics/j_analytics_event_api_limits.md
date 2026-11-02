> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-analytics
source: "Google Drive folder 'aihivemind' (brain/analytics), imported 2026-10-23, scrubbed"
---
# AnalyticsService Event API and Limits
Skills: [[skill_analytics]] (+ [[skill_progression_economy]] [[skill_scripting_luau]])
Source: `creator-docs/content/en-us/production/analytics/{economy-events,funnel-events,custom-events,custom-fields,alerts,custom-dashboards,error-report}.md`
- All AnalyticsService events are server-only and only from published games (not client, not Studio).
- Economy: LogEconomyEvent(player, FlowType Source/Sink, currency, amount, endingBalance, transactionType, itemSku); types IAP, TimedReward, Onboarding, Shop, Gameplay, ContextualPurchase; up to 5 currencies.
- Up to 3 custom fields per event (Enum.AnalyticsCustomFieldKeys), max 8,000 unique combos; put variety in fields, not event names (names have a tighter cardinality cap).
- Up to 100 custom events per game; charts aggregate daily (wait up to 24 h).
- Funnels: up to 10 funnel tabs; onboarding funnel for first-session steps.
- Limits: 20 alerts, 20 custom dashboards, 100 rules per experience; error report tracks 500 errors + 500 warnings.
Related: [[h_analytics_dashboards_metrics]] · [[h_virtual_economy_balancing]] · [[h_configs_experiments]]
