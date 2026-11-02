---
title: "Live-ops calendar template"
tags: [research, liveops, template, calendar, planning]
date: 2026-10-25
status: template-implementation-false
---
# Live-ops calendar template

**Purpose.** A reusable 12-week plan for SMASH updates, events, balance passes and communication, built from the cadence rules in this track. Copy the table into a sheet; each row is a week.

## How to use it
- Plan 12 weeks ahead, commit only 4 weeks firmly (the rest are pencilled).
- Each week has at most **one** player-facing headline.
- Every row lists the KPI to watch and the comparison window (the week before).
- Every shipped row gets a dated line in [History/Timeline](../../../99%20Vault%20Administration/History/Timeline.md) and the touched hero or system note (vault rule).
- No row authorises publishing; releases stay the owner's action.

## Fixed rhythms
- **00:00 UTC daily**: daily shop and dailies roll over (existing).
- **Monday 00:00 UTC**: weeklies roll over (existing).
- **Every 2 weeks (Tue-Thu)**: content drop (2-3 heroes or a skin batch) or balance minor, alternating so they don't stack.
- **Every 4-5 weeks**: themed event, 7-14 days, with its own currency ([63](63%20Events%20with%20their%20own%20currency%20and%20shop.md)).
- **Every 2-3 months**: major (mode release or season start), submitted for Off-Platform Featuring 7+ days before ([64](64%20Roblox%20event%20surfaces%20and%20featuring.md)).
- **1 week rest** between seasons.
- **Update announcement**: max one per 3 days; one per drop ([48](48%20Experience%20notifications%20and%20update%20announcements.md)).

## 12-week template (example fill, all items proposals)
| Wk | Headline | Content | Balance | Event | Comms | KPI and comparison |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | New heroes A + B | 2 heroes (free trial weekend first, [28](28%20Power%20creep%20and%20the%20new-hero%20launch%20window.md)) | none | none | update announcement; Discord notes | new-hero pick and placement; D1 of week's new users vs wk 0 |
| 2 | none | QoL item | none | event page created (private) | none | first-session retention chart |
| 3 | Balance minor | none | 5-8 heroes incl. A, B | event page public; Notify Me push | patch notes with reasons ([26](26%20Patch%20notes%20that%20explain%20intent.md)) | tier poll; flags in [27](27%20Balance%20spreadsheet%20template.md) |
| 4 | Event: Lantern War | event map variant, event shop | none | event runs 10 days | announcement; Discord event | play days per user vs wk 3; Credits net flow flat |
| 5 | (event continues) | skin batch in event shop | hotfix only | event ends | recap post | event cohort D7 vs pre-event cohort |
| 6 | New heroes C + D | 2 heroes | none | none | announcement | as wk 1 |
| 7 | none | QoL + bug batch | none | none | none | error report, crash chart |
| 8 | Balance minor | none | 5-8 heroes | none | patch notes | as wk 3 |
| 9 | Season 1 teaser | season pass UI in build (flag off) | none | event page for season (private) | Discord teaser | none |
| 10 | Season 1 starts | season pass on (config), final reward on lobby plinth | none | season event page public; featuring submitted wk 9 | announcement | pass XP progress distribution; D7 |
| 11 | New heroes E + F | 2 heroes | none | season | announcement | as wk 1 |
| 12 | Balance minor | none | 5-8 heroes | season | patch notes | season tier progress vs plan |

## Header row (CSV)
```
Week,StartDate,Headline,Content,Balance,Event,Comms,ConfigFlags,KPI,ComparisonWindow,Owner,Status,TimelineLine
```
Status values: Pencilled, Committed, In build, Live, Reviewed.

## Failure checklist (calendar hygiene)
- [ ] No two headlines in one week.
- [ ] Balance minor never in the same week as a content drop.
- [ ] Every event has an EV check and an end date.
- [ ] Every row has a KPI and a comparison window.
- [ ] Held-back roster drawn down slowly enough to last (about 80 heroes at 2-3 per fortnight is about a year).
- [ ] Holidays and school calendars noted (traffic swings).
- [ ] Owner workload realistic (Roblox LiveOps guidance on sustainable pace).

## Sources
- Roblox, LiveOps essentials, LiveOps planning, Content updates: https://create.roblox.com/docs/production/game-design/liveops-essentials, https://create.roblox.com/docs/production/game-design/liveops-planning, https://create.roblox.com/docs/production/game-design/content-updates. Read in full.
- Roblox, Season pass design (one-month seasons, one-week rest): https://create.roblox.com/docs/production/game-design/season-pass-design.
- Roblox, Experience events (announcement limits; featuring 7 days ahead): https://create.roblox.com/docs/production/promotion/experience-events.
- Local: [Daily and weekly quests](../../SMASH%20Systems/Daily%20and%20weekly%20quests.md), [Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md), [Public release](../../SMASH%20Systems/Public%20release.md).

## Evidence limits
The example fill is a plan shape, not an agreed schedule. Week timing ignores real holidays.

## Next exercise
Fill weeks 1-4 with real candidate heroes and one event idea, and review with the owner.

Related: [Track L index](INDEX.md) · [62 Cadence](62%20LiveOps%20update%20types%20and%20sustainable%20cadence.md) · [25 Patch cadence](25%20Patch%20cadence%20hotfix%20minor%20and%20major.md) · [56 Season pass](56%20Season%20pass%20design%20for%20SMASH.md)
