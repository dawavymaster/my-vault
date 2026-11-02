---
title: "Patch cadence: hotfix, minor and major"
tags: [research, design, balance, liveops, cadence]
date: 2026-10-25
status: research-complete-implementation-false
---
# Patch cadence: hotfix, minor and major

**Purpose.** Give balance changes a predictable rhythm, so players know when to expect them and the team is not reacting every day.

## Mechanism
Studios describe tiers of change:
- **Emergency hotfix**: Riot's Wild Rift framework considers one when a champion is above 56% win rate across the board. Reserved for broken outliers and bugs.
- **Minor, reactive patch**: Overwatch's lead hero designer described mid-cycle patches that look at the first two weeks of a new meta and trim what is performing at the top (reported recap).
- **Major patch**: planned changes, reworks and new heroes, usually aligned with seasons.
Heroes of the Storm devs add that too many changes at once hide cause and effect, and that small numeric tweaks are fast and low-risk while reworks fix design problems but take longer and can upset fans.

Roblox's own docs suggest smaller updates on existing mechanics every 2-4 weeks and bigger feature updates every 2-3 months for D30 retention ([62](62%20LiveOps%20update%20types%20and%20sustainable%20cadence.md)).

## Application to Smash Universe
Proposed SMASH rhythm:

| Tier | Trigger | Frequency | Scope |
| --- | --- | --- | --- |
| Hotfix | crash, exploit, softlock, a hero at God tier by every measure | as needed | 1 issue |
| Balance minor | two weeks after a content drop | every 2 weeks | 5-8 heroes, numbers only |
| Content update | new heroes, skins, map | every 2-4 weeks | 2-4 heroes or one map |
| Major | new mode (2v2, Duels release), season start, system change | every 2-3 months | system-level |

Practical rules:
- Use [Configs](44%20Experiments%20and%20configs%20for%20safe%20tuning.md) for numeric tuning where possible so balance minors do not need a full republish and server restart.
- Do not stack a balance minor on the same day as a content update; the cause of any shift becomes unclear.
- Release on weekdays before the Saturday traffic peak ([65](65%20Server%20restarts%20and%20release%20timing.md)) so problems surface before the busiest day.
- Every change goes in [History/Timeline](../../../99%20Vault%20Administration/History/Timeline.md) and the hero note (vault rule).

## Failure checklist
- [ ] Balance changes ship daily because of chat complaints.
- [ ] A hotfix bundles unrelated balance changes.
- [ ] A content update and balance pass land together, then numbers move and nobody knows why.
- [ ] Changes live only in code, not in the vault or patch notes.
- [ ] A Saturday-morning release breaks the peak.

## Sources
- Riot Wild Rift balance framework (56% emergency guideline): https://wildrift.leagueoflegends.com/en-us/news/dev/dev-balance-framework-update/ (summary).
- Blizzard forums, Overwatch Twitter Spaces recap (minor reactive patches; reported): https://us.forums.blizzard.com/en/overwatch/t/739000/1 (community recap; lead).
- Blizzard Watch, HotS devs on balance changes: https://blizzardwatch.com/2018/05/16/heroes-storm-devs-explain-make-balance-changes (summary).
- Roblox, Retention (update frequencies for D30): https://create.roblox.com/docs/production/analytics/retention. Read in full.

## Evidence limits
The Overwatch cadence detail is from a forum recap, not an official article. The SMASH table is a proposal for a small team and has not been agreed with the owner.

## Next exercise
Turn the table into the first two months of the [live-ops calendar](66%20Live-ops%20calendar%20template.md).

Related: [Track L index](INDEX.md) · [11 Nerf psychology](11%20Nerf%20psychology%20and%20buff-first%20tuning.md) · [26 Patch notes](26%20Patch%20notes%20that%20explain%20intent.md) · [Release annotations and observation windows](../../Development%20Studies/Analytics%20and%20live%20operations/Release%20annotations%20and%20observation%20windows.md)
