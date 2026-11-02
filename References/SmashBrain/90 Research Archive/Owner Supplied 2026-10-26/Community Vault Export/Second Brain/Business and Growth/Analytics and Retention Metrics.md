> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [business-growth, type/analytics]
---
# Analytics and Retention Metrics

**Summary:** Creator Hub analytics tell you whether players come back (retention) and whether they pay (monetization). Learn the core metrics, check the dashboards on a regular schedule, and change one thing at a time. ([Analytics overview](https://create.roblox.com/docs/en-us/production/analytics.md), checked 2026-10-23)

## Core metrics (definitions from the docs)
| Metric | Meaning |
|---|---|
| **D1 / D7 / D30 retention** | Percentage of a cohort (grouped by first-play date) that returns 1, 7, or 30 days later ([Retention](https://create.roblox.com/docs/en-us/production/analytics/retention.md), checked 2026-10-23) |
| **DAU** | Daily active users |
| **Payer conversion** | Percentage of DAU who made a purchase ([Monetization analytics](https://create.roblox.com/docs/en-us/production/analytics/monetization.md), checked 2026-10-23) |
| **ARPPU** | Average Robux revenue per paying user |
| **ARPDAU** | Average revenue per DAU = **payer conversion × ARPPU** |
| **7D / 30D revenue per user** | Cohort revenue in the first 7 or 30 days after first play ([Monetization analytics](https://create.roblox.com/docs/en-us/production/analytics/monetization.md), checked 2026-10-23) |

## Dashboards (Creator Hub > your game > Monitoring/Analytics)
- **Retention:** cohort table, D1/D7/D30 trends, benchmark comparison.
- **Monetization:** revenue, payer conversion, ARPPU, ARPDAU, per-product breakdown.
- **Benchmarks:** compare against similar games. Scorecards need **100+ DAU**, and the watchlist holds up to **9** games. ([Analytics overview](https://create.roblox.com/docs/en-us/production/analytics.md), checked 2026-10-23)
- Benchmark data is **confidential** under the Terms of Use, so don't post it publicly. ([Analytics overview](https://create.roblox.com/docs/en-us/production/analytics.md), checked 2026-10-23)
- **Error Report:** see [[Bug Fixing and QA Playbook]].
- **In-game segments:** `AnalyticsService:GetPlayerSegmentsAsync` (if enabled) lets you tailor offers to each player segment. ([Monetization analytics](https://create.roblox.com/docs/en-us/production/analytics/monetization.md), checked 2026-10-23)

## Improving retention (from the Retention docs, checked 2026-10-23)
- [ ] Keep the first-time user experience (FTUE) short. The docs suggest players reach the fun within about **5 minutes or less**.
- [ ] Give players reasons to return: daily rewards, progression, social features. See Guide - Daily Rewards with DataStore.
- [ ] Update regularly: the docs suggest smaller updates every **2 to 4 weeks** and bigger ones every **2 to 3 months**. See [[LiveOps and Events]].
- [ ] Compare cohorts before and after each update. Change one major variable at a time.

## Improving monetization (practical tips, not official numbers)
- [ ] Low conversion: make your first offer cheap and high-value, and place the shop where players see it.
- [ ] Low ARPPU: add durable items (passes) and higher-value bundles.
- [ ] Check per-product sales to remove dead items.
- [ ] Stay within honest-pricing rules. See [[Roblox Policies and Age Guidelines]].

## Weekly review checklist
- [ ] DAU trend and D1/D7 for the latest cohorts
- [ ] Payer conversion, ARPPU, ARPDAU vs last week
- [ ] Top 5 products by revenue
- [ ] New errors in Error Report since the last release
- [ ] Note what shipped this week so you can match it to the numbers

## Related
- [[LiveOps and Events]] · Developer Products · [[Thumbnails and Icons (Second Brain)|Thumbnails and Icons]] · [[Business and Growth Home]]
- Drive Import: h_analytics_dashboards_metrics, Extras - Analytics

## Sources
- [Analytics overview](https://create.roblox.com/docs/en-us/production/analytics.md), checked 2026-10-23
- [Retention analytics](https://create.roblox.com/docs/en-us/production/analytics/retention.md), checked 2026-10-23
- [Monetization analytics](https://create.roblox.com/docs/en-us/production/analytics/monetization.md), checked 2026-10-23
