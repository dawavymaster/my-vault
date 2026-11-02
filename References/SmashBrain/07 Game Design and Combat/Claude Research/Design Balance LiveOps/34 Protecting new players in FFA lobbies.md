---
title: "Protecting new players in FFA lobbies"
tags: [research, design, onboarding, matchmaking, ffa]
date: 2026-10-25
status: research-complete-implementation-false
---
# Protecting new players in FFA lobbies

**Purpose.** Keep a first-week player from being farmed by veterans in public FFA, without splitting a small player base into empty servers.

## Mechanism
Building blocks from the sources:
- Roblox matchmaking can weight servers by attributes, including custom ones such as skill ([24](24%20Matchmaking%20signals%20and%20server%20scoring.md)).
- Roblox's onboarding guidance suggests experimenting with matchmaking during the first-time experience to find which groupings lead to better long-term engagement.
- Glicko-style ratings start new players with high uncertainty so the system learns them quickly ([23](23%20Hidden%20skill%20rating%20with%20Elo%20and%20Glicko-2.md)).
- Riot's frameworks treat "strong only against average players" as its own balance problem ([19](19%20Skill%20bands%20before%20win%20rates.md)).
- Roblox's retention page notes D1 drops after large new-user influxes; first experiences are fragile.

## Application to Smash Universe
Existing protections: 2.5 s hidden spawn protection; late joiners start with zero KOs and keep their hero; bots fill to six slots and leave when humans join ([Match flow](../../SMASH%20Systems/Match%20flow.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md)).

Additions to consider, cheapest first:
1. **New-player bot share**: for a player's first few rounds, prefer servers where bots hold more slots, with gentler bot personalities and hit tokens ([32](32%20Bot%20difficulty%20through%20tokens%20and%20accuracy.md)).
2. **Matchmaking soft preference**: a custom attribute "rounds played band" with a modest weight, so new players lean toward servers with other new players without blocking friends.
3. **Spawn placement** away from the current fight leader.
4. **Rewards that don't depend on winning**: Credits for round completion (already 75), damage dealt quests, first-KO bonus.
5. **Veteran incentive**: give veterans their own goals (weekly quests, Duels later) so farming newcomers is not the best use of time.

Measure: new-band D1 retention and first-session deaths before first KO.

## Failure checklist
- [ ] A first-day player meets several veterans with rare heroes in their first round.
- [ ] Skill matching at low population leaves new players alone with bots forever.
- [ ] New players get secret damage boosts (breaks fairness and trust).
- [ ] Friends of different skill cannot play together.
- [ ] Protection never ends, so players are shocked later.

## Sources
- Roblox, Matchmaking and Server scoring: https://create.roblox.com/docs/matchmaking and https://create.roblox.com/docs/matchmaking/scoring. Read in full.
- Roblox, Onboarding (matchmaking experiments in FTUE): https://create.roblox.com/docs/production/game-design/onboarding. Read in full.
- Roblox, Retention (cohort dips after influxes): https://create.roblox.com/docs/production/analytics/retention. Read in full.
- Local: [Match flow](../../SMASH%20Systems/Match%20flow.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md), [Spawn placement as reengagement design](../../Development%20Studies/Game%20design/Spawn%20placement%20as%20reengagement%20design.md), [Party skill gaps and shared fun](../../Development%20Studies/Game%20design/Party%20skill%20gaps%20and%20shared%20fun.md).

## Evidence limits
None of the additions has been tested; population size will decide which are possible.

## Next exercise
Define the "new player" flag precisely (rounds played under N, or account days under M) and list every system that would read it.

Related: [Track L index](INDEX.md) · [30 First five minutes](30%20First%20five%20minutes%20onboarding%20for%20a%20fighter.md) · [24 Matchmaking](24%20Matchmaking%20signals%20and%20server%20scoring.md) · [40 Retention](40%20Retention%20D1%20D7%20D30%20for%20SMASH.md)
