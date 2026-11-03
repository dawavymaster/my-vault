---
title: Launch & Live-Ops Checklist
created: 2026-11-03
tags:
  - deployment
  - launch
  - live-ops
type: reference
status: active
up: "[[CI-CD-Pipelines]]"
---

# Launch & Live-Ops Checklist

## TL;DR
- [[CI-CD-Pipelines]] gets the build to production; this note covers everything a player sees before and after they press Play.
- Before launch: store page, first 60 seconds, analytics events, monetization check.
- After launch: watch retention and session length in Creator Hub weekly; ship on a fixed cadence and log every update.

## 1. Store Page
- [ ] Icon: readable at 150 px, one clear subject, no small text.
- [ ] Thumbnails: 3–5, gameplay first; one shows multiplayer/crew play.
- [ ] Title + description: genre and hook in the first line; controls and update notes below.
- [ ] Maturity / content questionnaire completed; content matches the label.
- [ ] Genre, devices (PC / mobile / console / VR) and max players set correctly.
- [ ] Social links and group set up.

## 2. First 60 Seconds ([[Moment-to-Moment-Loop]])
- [ ] Player is moving and doing something within 10 s of spawning; no wall of text.
- [ ] First reward lands inside the first minute.
- [ ] Mobile: controls fit the screen, buttons ≥ 44 px, UI tested on a small phone.
- [ ] Loads acceptably on a low-end device ([[Performance-Budgets]]).

## 3. Analytics
- [ ] Funnel events for onboarding steps (spawn → first action → first reward → first expedition).
- [ ] Economy events for faucets and sinks ([[Economy-Telemetry-and-Levers]]).
- [ ] Custom events fire server-side only ([[Security-Standards]]).

## 4. Monetization
- [ ] Every pass and product passes [[Monetization-Guardrails]].
- [ ] Purchases tested in a test place; `ProcessReceipt` is idempotent ([[DataStore-Protocol]]).
- [ ] Prices recorded in [[Ideas-Inbox#2. Game Pass / Dev Product Ideas]] once final.

## 5. Launch Day
- [ ] [[Playtest-Checklist]] passed on the release build.
- [ ] Rollback plan ready ([[CI-CD-Pipelines#5. Rollback]]).
- [ ] Watch server errors and the Developer Console for the first hours.

## 6. Live-Ops (weekly)
| Metric (Creator Hub) | Watch for |
|---|---|
| D1 / D7 retention | Drops after an update → check that update first |
| Avg session length | Falls → loop or content gap ([[Loop-Health-Checklist]]) |
| Concurrent users / visits | Trends after thumbnail or update changes |
| Revenue per paying user | Spikes or drops after price changes |
| Error rate | Any new error type → [[Bug-Tracker]] |

- Ship updates on a fixed cadence; note each one (date, changes, metric before/after) in the changelog below.
- Change one store-page item at a time (icon, thumbnail) so the effect is measurable.

## Changelog
<!-- YYYY-MM-DD: version: changes; metric before → after -->

## Related
- [[CI-CD-Pipelines]] · [[Playtest-Log]] · [[Monetization-Guardrails]] · [[Economy-Telemetry-and-Levers]]
