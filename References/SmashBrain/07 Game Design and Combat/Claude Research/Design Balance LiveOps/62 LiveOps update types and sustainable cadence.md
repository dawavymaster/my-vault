---
title: "LiveOps update types and sustainable cadence"
tags: [research, liveops, cadence, production]
date: 2026-10-25
status: research-complete-implementation-false
---
# LiveOps update types and sustainable cadence

**Purpose.** Plan SMASH's post-launch updates as a mix of types a small team can actually sustain, so players always have something new without the owner burning out.

## Mechanism
Roblox's LiveOps essentials, LiveOps planning and Content updates pages:
- **Four update types**: content cadence (small frequent content on existing systems), major updates (new systems: social, competitive, collections, live events; months of work), quality-of-life improvements (UI, flows, accessibility, performance), and bug fixes (prioritise by severity, effort and number of players affected).
- **Content cadence** reuses existing systems: art-led variants (pets, vehicles, weapons, maps, quests) produced by few people. Keep each cadence release under about three weeks of effort; many games ship every two weeks to a month. Themed releases help. Content should not be consumed instantly: use progression, limited-time content, or season passes to stretch it.
- **Retention page**: smaller updates every 2-4 weeks, bigger features every 2-3 months.
- **Best practices**: listen to players (and the reasoning behind requests, often via Discord and groups); connect every feature to the core loop; use analytics; protect the team's mental health and be realistic about capacity.
- **Planning**: define KPIs per event, consider economic impact of rewards, communicate inside and outside the game, monitor with timely and comparable data (compare the week before and after).

## Application to Smash Universe
SMASH's cadence assets already exist:
- **Held-back roster**: about 80 heroes beyond the public 60 ([Public release](../../SMASH%20Systems/Public%20release.md)), each an art-and-kit drop.
- **Held-back maps**: Watchtower, Safehouse, Gotham.
- **Held-back modes**: 2v2, Zombies, Duels/CLASH, Story Campaign: these are "major updates" already built.
- **Skins**: batches like Skins327 are staff-only until release.

Proposed rhythm:
- Every 2 weeks: 2-3 heroes or a skin batch (content cadence) + a balance minor ([25](25%20Patch%20cadence%20hotfix%20minor%20and%20major.md)).
- Every 4-5 weeks: a themed mini-event ([63](63%20Events%20with%20their%20own%20currency%20and%20shop.md)).
- Every 2-3 months: a mode release (2v2, then Duels) or a season start ([56](56%20Season%20pass%20design%20for%20SMASH.md)).
- Continuous: QoL and bug fixes, one visible QoL item per update.
Pace releases from the held-back pool so it lasts: 80 heroes at 2-3 per fortnight is roughly a year of hero drops.

## Failure checklist
- [ ] Releasing the whole held-back roster at once.
- [ ] Every update is a new system (unsustainable).
- [ ] No QoL in months while bugs pile up.
- [ ] Events with no KPI and no before/after comparison.
- [ ] Owner workload not considered when committing to a cadence.

## Sources
- Roblox, LiveOps essentials: https://create.roblox.com/docs/production/game-design/liveops-essentials. Read in full.
- Roblox, LiveOps planning: https://create.roblox.com/docs/production/game-design/liveops-planning. Read in full.
- Roblox, Content updates: https://create.roblox.com/docs/production/game-design/content-updates. Read in full.
- Roblox, Retention (update frequency): https://create.roblox.com/docs/production/analytics/retention.
- Local: [Public release](../../SMASH%20Systems/Public%20release.md), [Economy shop and skins](../../SMASH%20Systems/Economy%20shop%20and%20skins.md), [Live content calendars and player trust](../../Development%20Studies/Analytics%20and%20live%20operations/Live%20content%20calendars%20and%20player%20trust.md).

## Evidence limits
The size of the held-back roster is approximate (vault lists about 140 hero notes; not all may be playable). The cadence is a proposal.

## Next exercise
Order the held-back heroes into release slices of 2-3 by family and fame, as input to the [calendar](66%20Live-ops%20calendar%20template.md).

Related: [Track L index](INDEX.md) · [66 Calendar](66%20Live-ops%20calendar%20template.md) · [65 Release timing](65%20Server%20restarts%20and%20release%20timing.md) · [Plan a social game's growth without spending its reliability](../../Studio%20Mastery/Player%20Experience%20and%20Production/20%20Plan%20a%20social%20games%20growth%20without%20spending%20its%20reliability.md)
