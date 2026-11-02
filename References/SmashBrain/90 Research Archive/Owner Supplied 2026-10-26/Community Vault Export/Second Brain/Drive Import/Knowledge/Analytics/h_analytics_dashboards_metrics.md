> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-analytics
source: "Google Drive folder 'aihivemind' (brain/analytics), imported 2026-10-23, scrubbed"
---
# Creator Analytics: Key Metrics and Where to Look
Skills: [[skill_analytics]] (+ [[skill_publishing_growth]], [[skill_game_design]])
Source: `roblox-docs/analytics/*` (overview, retention, discovery, acquisition, feedback, custom-dashboards, alerts), `developer-jumpstart/image9,12,13,31,35`
- Core KPIs: DAU, concurrent users, average session/playtime, D1/D7/D30 retention, payer conversion rate, ARPPU, play-through rate, qualified play-through rate (QPTR).
- Benchmarks compare you to similar games (50th/90th percentile bars); below 50th on D1 or playtime = fix the first session first.
- Discovery: home recommendations use retrieval (candidate generators) then ranking by engagement signals - retention + playtime + QPTR from impressions matter most.
- QPTR per thumbnail: thumbnail markers on the chart show which one was live.
- Retention cohort table: rows = join week, columns = week 1..4 %, read diagonals for update effects.
- Breakdowns: platform, age group, OS, country, new vs returning, "when user first played", payer status.
- Funnels (LogFunnelStepEvent): onboarding/shop steps with conversion and drop % per step; renaming a step mid-range shows a warning.
- Custom events (LogCustomEvent) with Sum/Average/Count Unique aggregations and custom field breakdowns.
- Explore mode: build custom charts/tables, calculated metrics, overlays, smoothing; pin to Custom Dashboards.
- Alerts on metrics (crash rate > X, memory) + annotations mark updates on charts.
- Feedback: in-game feedback widget -> AI summary of praise/complaints; export chart or detailed data.
Related: [[h_configs_experiments]] · [[h_perf_crash_monitoring]] · [[h_virtual_economy_balancing]]
Linked from: [[h_live_ops_events_updates]] · [[h_promotion_ads_invites]] · [[h_roblox_revenue_products]] · [[j_analytics_event_api_limits]]
