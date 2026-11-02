---
title: "Balance telemetry with AnalyticsService"
tags: [research, design, analytics, telemetry, roblox]
date: 2026-10-25
status: research-complete-implementation-false
---
# Balance telemetry with AnalyticsService

**Purpose.** Plan the smallest set of Roblox analytics events that answers SMASH's balance questions, using the platform's built-in dashboards rather than a custom pipeline.

## Mechanism
Roblox's `AnalyticsService` offers three event families relevant here:
- **Custom events** (`LogCustomEvent`): counters or events with a numeric value. Up to 100 custom events per game. Aggregations include count, unique users, average, sum, min, max and average per user. Results appear on the Explore page, aggregated daily (up to 24 h delay).
- **Custom fields**: breakdown dimensions attached to events (up to three per event in the dashboards). Roblox explicitly recommends one event with a field (`PlantSeed` with field `Plant - Cabbage`) over many event names, because event names have a much tighter cardinality limit.
- **Funnel and economy events** ([42](42%20Funnels%20for%20onboarding%20shop%20and%20packs.md), [43](43%20Economy%20events%20for%20Credits%20sources%20and%20sinks.md)).
All of these can only be sent **from the server** and **in published games**, not from clients or Studio. Funnels doc adds: validate anything a client reports before logging, to keep exploiters out of the data.

## Application to Smash Universe
Proposed minimal event set (names are suggestions):

| Event | Value | Custom fields |
| --- | --- | --- |
| `RoundResult` | placement (1-6) | hero, band (tenure), map |
| `RoundKOs` | KOs this round | hero, band, map |
| `AbilityUsed` | 1 (counter) | hero, slot (M1/X/C/V/Q/G), outcome (hit/whiff/blocked) |
| `Parry` | 1 | hero, band |
| `NoControlSeconds` | longest stun interval | victim hero, source type |
| `UnfairVote` | 1 | voted hero |

Rules:
- Send `RoundResult` once per player per round at Results phase, only for humans; skip staff UserIds.
- Keep field values bounded: hero ids (about 140), slot (6), outcome (3), band (4), map (a few). Avoid UserIds or free text as field values.
- `AbilityUsed` can be high volume; batch by sending per-round sums ("events with values" can carry counts) to respect rate limits.
- Existing server hooks already exist for quests (confirmed hits, parries, ultimates, damage, via `QuestProgress`; [Daily and weekly quests](../../SMASH%20Systems/Daily%20and%20weekly%20quests.md)); telemetry can listen to the same server-only signals rather than adding new remotes.

## Failure checklist
- [ ] Events fired from LocalScripts (they will not arrive and invite spoofing).
- [ ] One event name per hero (cardinality blow-up; use a field).
- [ ] Testing telemetry in Studio and concluding it is broken (events only send in published games).
- [ ] Logging personal data in fields.
- [ ] No staff or bot exclusion.

## Sources
- Roblox, Custom events: https://create.roblox.com/docs/production/analytics/custom-events. Read in full.
- Roblox, Funnel events (server-only, exploit validation): https://create.roblox.com/docs/production/analytics/funnel-events. Read in full.
- Roblox, Economy events: https://create.roblox.com/docs/production/analytics/economy-events. Read in full.
- Not read: the "Event tracking limitations" page linked from these docs (exact rate limits unknown here).
- Local: [Daily and weekly quests](../../SMASH%20Systems/Daily%20and%20weekly%20quests.md), [Cardinality and field budgets](../../Development%20Studies/Analytics%20and%20live%20operations/Cardinality%20and%20field%20budgets.md), [Data minimization in gameplay analytics](../../Development%20Studies/Analytics%20and%20live%20operations/Data%20minimization%20in%20gameplay%20analytics.md).

## Evidence limits
Rate limits and the exact number of custom fields per event were not verified from the limitations page. No event is implemented.

## Next exercise
Read https://create.roblox.com/docs/production/analytics/event-types and record the rate limits next to the table above before any implementation brief.

Related: [Track L index](INDEX.md) · [18 FFA metrics](18%20Win%20rate%20and%20pick%20rate%20analogues%20for%20FFA.md) · [21 Correlation traps](21%20Correlation%20traps%20in%20hero%20statistics.md) · [27 Spreadsheet](27%20Balance%20spreadsheet%20template.md)
