---
title: "Funnels for onboarding, shop and packs"
tags: [research, roblox, analytics, funnel]
date: 2026-10-25
status: research-complete-implementation-false
---
# Funnels for onboarding, shop and packs

**Purpose.** Define the step funnels SMASH should log so drop-offs in the first session and in the shop show up on Roblox's Funnel dashboard.

## Mechanism
Roblox Funnel events (`AnalyticsService`):
- **One-time funnels** use `LogOnboardingFunnelStepEvent(player, step, name)` or `LogFunnelStepEvent` without a session id; each step counts once per user.
- **Recurring funnels** (a shop visit) use `LogFunnelStepEvent(player, funnelName, funnelSessionId, step, name)` with a GUID per visit; Roblox tracks the 10 most recent session ids per user per funnel.
- Up to 10 funnels on the dashboard. A user with no events in a funnel for 180 days resets as new.
- Repeated steps count once; skipped steps auto-complete earlier steps; filters apply only to the first step; funnels display by entry-date cohort.
- After changing steps, set the date range from the change date, or steps mix.
- Server-only, published games only. Validate client-reported steps on the server (reject impossible step numbers) to keep exploiters out.

## Application to Smash Universe
**Onboarding funnel (one-time)**
1. Joined (on PlayerAdded)
2. Loading screen finished
3. Hero selected
4. Entered first round
5. First hit landed
6. First KO
7. First round completed (results shown)
8. First daily quest claimed
9. Joined a second session (log on the next session's join if step 7 already done)

**Shop funnel (recurring)**: shop opened, item previewed, purchase prompt shown, purchase succeeded (server receipt), item equipped.

**Pack funnel (recurring)**: pack card viewed, odds/details opened, open pressed, Credits spent (server), reveal completed, hero equipped or played within 24 h.

**Robux credits funnel (recurring)**: GET CREDITS viewed, product prompt shown, receipt processed.

Most steps already have server events: round entry, hits and KOs feed quests; receipts go through `ProcessReceipt`; pack opening is server-side `Economy.OpenPack192` ([Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md)).

## Failure checklist
- [ ] Steps logged from the client without validation.
- [ ] Funnel step names changed mid-month and charts read across the change.
- [ ] A reveal-animation step treated as the grant step (grant happens on the server first).
- [ ] More than 10 funnels planned.
- [ ] Shop funnel without a session GUID, so repeat visits merge.

## Sources
- Roblox, Funnel events: https://create.roblox.com/docs/production/analytics/funnel-events. Read in full.
- Roblox, Retention (track each core-loop step, fix the biggest drop): https://create.roblox.com/docs/production/analytics/retention. Read in full.
- Local: [Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md), [Onboarding funnels with observable steps](../../Development%20Studies/Analytics%20and%20live%20operations/Onboarding%20funnels%20with%20observable%20steps.md), [Reward grants independent of reveal animation](../../Development%20Studies/Economy%20and%20progression/Reward%20grants%20independent%20of%20reveal%20animation.md), [Recurring sessions and funnel identity](../../Development%20Studies/Analytics%20and%20live%20operations/Recurring%20sessions%20and%20funnel%20identity.md).

## Evidence limits
Step 9 depends on knowing a returning session, which needs a profile flag. Nothing is implemented.

## Next exercise
For each funnel step, name the server function or event where the log call would live, as an implementation brief for an authorised session.

Related: [Track L index](INDEX.md) · [30 First five minutes](30%20First%20five%20minutes%20onboarding%20for%20a%20fighter.md) · [43 Economy events](43%20Economy%20events%20for%20Credits%20sources%20and%20sinks.md) · [22 Telemetry](22%20Balance%20telemetry%20with%20AnalyticsService.md)
