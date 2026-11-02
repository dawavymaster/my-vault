---
title: "Retention D1, D7 and D30 for SMASH"
tags: [research, roblox, analytics, retention]
date: 2026-10-25
status: research-complete-implementation-false
---
# Retention D1, D7 and D30 for SMASH

**Purpose.** Know what each retention number is asking SMASH to fix, and how to read the Roblox retention dashboard correctly.

## Mechanism
Roblox's Retention page:
- **Cohorts by first play date**: D1, D7 and D30 for 06/20 all describe users who first played on 06/20. Recent D7 and D30 points are empty until the days pass. Dips after big influxes of new users are normal and temporary.
- Daily cohorts (first 10 days) and weekly cohorts (10 weeks) also show cumulative 7-day playtime, 7-day payer conversion, and 7- and 30-day revenue per user, so you can judge whether players acquired during an event behave differently.
- **D1** is about the **core loop, first-time experience and performance**: brief tutorial, a joyful moment after the first loop, preview of progress; track each step; fix the biggest drop; aim for the fun within five minutes; monitor crashes and frame rate.
- **D7** is about the **progression system**: clear short and long goals, variety, balanced difficulty; measure how players distribute across progression levels.
- **D30** is about the **"ending system"**: what veterans do after the main goals. Suggested cadence: smaller updates on existing mechanics every 2-4 weeks, bigger features every 2-3 months; social systems (trading, parties, guilds, PvP, tournaments, leaderboards).

Outside reference (mobile, not Roblox): GameAnalytics' benchmark write-ups put top-quartile mobile D1 around 26-28% and median D7 around 3-4% for 2024 data; median D28 below 1% in the Q1 2024 set. Treat these as a rough sense of scale only.

## Application to Smash Universe
| Window | SMASH question | Lever |
| --- | --- | --- |
| D1 | Did the first session deliver a fun fight and a goal? | onboarding, first-fight time, performance on phones ([30](30%20First%20five%20minutes%20onboarding%20for%20a%20fighter.md)) |
| D7 | Is there a reason to come back daily? | daily quests, daily shop, unlock pace ([35](35%20Hero%20unlock%20pacing%20and%20the%20free%20roster.md)) |
| D30 | What does a veteran with many heroes do? | Duels/2v2 release, seasons, events, mastery goals, leaderboards ([56](56%20Season%20pass%20design%20for%20SMASH.md), [62](62%20LiveOps%20update%20types%20and%20sustainable%20cadence.md)) |

Reading rules: compare cohorts acquired before and after an update; split by acquisition source when possible (event players differ from organic); never compare a holiday cohort with a school-week cohort without noting it.

## Failure checklist
- [ ] Reading a D30 point that hasn't matured.
- [ ] Panicking at a D1 dip right after a large influx.
- [ ] Fixing D30 (more content) when D1 is the real problem.
- [ ] Comparing SMASH's numbers directly with mobile benchmarks.
- [ ] No release annotations, so cohort changes can't be tied to updates.

## Sources
- Roblox, Retention: https://create.roblox.com/docs/production/analytics/retention. Read in full.
- Roblox, Analytics overview (metric definitions; benchmarks need 100+ DAU): https://create.roblox.com/docs/production/analytics (summary).
- GameAnalytics benchmark write-ups via GameDev Reports: https://gamedevreports.substack.com/p/gameanalytics-mobile-gaming-benchmarks and https://gamedevreports.substack.com/p/gameanalytics-benchmarks-in-mobile (secondary summaries of a mobile report; lead).
- Local: [Cohort interpretation and retention windows](../../Development%20Studies/Analytics%20and%20live%20operations/Cohort%20interpretation%20and%20retention%20windows.md), [Design reasons to return that respect time away](../../Studio%20Mastery/Player%20Experience%20and%20Production/08%20Design%20reasons%20to%20return%20that%20respect%20time%20away.md).

## Evidence limits
Mobile benchmarks were read through secondary summaries and are not Roblox numbers. SMASH's retention data was not viewed.

## Next exercise
Record SMASH's last four weekly cohorts' D1/D7 into the Decisions tab baseline before the next content update.

Related: [Track L index](INDEX.md) · [36 Recommendations](36%20How%20Roblox%20recommendations%20rank%20a%20game.md) · [41 Session length](41%20Session%20length%20and%20natural%20stopping%20points.md) · [65 Release timing](65%20Server%20restarts%20and%20release%20timing.md)
