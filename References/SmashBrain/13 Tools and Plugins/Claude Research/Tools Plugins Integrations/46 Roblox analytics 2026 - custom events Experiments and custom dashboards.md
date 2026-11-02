---
title: "Roblox analytics 2026 - custom events Experiments and custom dashboards"
tags: [tools, research, campaign-2026-10-25, analytics, roblox, builtin]
date: 2026-10-25
---

# Roblox analytics 2026 - custom events Experiments and custom dashboards

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
What is new or relevant in Roblox analytics, beyond the prior AnalyticsService note:
- **Custom events:** `AnalyticsService:LogCustomEvent(player, name, value?)` is server-only and works only in published games. It allows **up to 100 event names per game**, and data is aggregated daily.
- **Experiments (A/B testing)** through **ConfigService**. Runs last 14–60 days, with up to 2 variants and a rollout percentage. Players enrol through the per-player snapshot call.
- **Custom Dashboards:** announced 2026-09-01, up to 20 per game, shareable.
- **Content maturity questionnaire:** replaced Experience Guidelines. An inaccurate questionnaire restricts the audience.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Custom events docs](https://create.roblox.com/docs/production/analytics/custom-events) | docs | 2026-10-25 |
| [Experiments docs](https://create.roblox.com/docs/production/experiments) | updated 2026-10 | 2026-10-25 |
| [Content maturity docs](https://create.roblox.com/docs/production/promotion/content-maturity) | docs | 2026-10-25 |

## Maintenance, license and cost
Free and built in.

## How it plugs into SMASH
1. **Event budget:** with only 100 names, use few event names with custom fields. Proposed set:
   - `HeroPicked` (field: hero)
   - `RoundEnd` (fields: result, duration)
   - `UltimateUsed` (field: hero)
   - `TutorialStep` (funnel)
   - `ShopView` and `ShopPurchase` (economy)
2. **First experiment:** an onboarding variant via ConfigService, owned by the `smash-onboarding` and `smash-analytics` agents.
3. **Content maturity:** a battlegrounds game with stylised violence likely fits Mild or Moderate. The owner should fill in the questionnaire accurately before the [public release](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Public%20release.md).
4. **Privacy:** no third-party telemetry and no personal data beyond what Roblox analytics already handles.

## Risks
- Event-name exhaustion.
- Misread daily aggregates.
- Running experiments on the live game is an owner decision.

## Verdict
**adopt-candidate** (native). Prefer it over GameAnalytics (prior research) because it needs no third-party SDK.

## Destination witness (prove before adopting)
In a published **test** experience, log one custom event 10 times. Pass when it appears in the Explore page within 24 hours with the correct count and field breakdown.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
