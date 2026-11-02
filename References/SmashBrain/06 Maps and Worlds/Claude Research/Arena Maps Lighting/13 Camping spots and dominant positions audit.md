---
title: Camping spots and dominant positions audit
tags: [maps, balance, camping, audit, research, track-n]
date: 2026-10-25
---
# Camping spots and dominant positions audit

## Purpose
A repeatable way to find spots on a map that are too good: always useful, cheap to reach and obvious. Fix them before players turn them into a dominant strategy.

## Mechanism (own words)
The Level Design Book's map balance chapter scores every area on three axes:
- **Utility:** why go or stay there.
- **Cost:** how hard it is to reach and hold, and what you give up elsewhere by being there.
- **Information:** whether players know about it, how much they must track, and whether there are hidden costs.

An area with high utility, low cost and obvious information becomes a **dominant strategy**: everyone uses it and the rest of the map stops mattering. Good areas are useful only in some game states, carry weaknesses that stop players staying forever, and leave room for entertaining mistakes.

The book's quick tactical test asks three questions:
1. Can an attacker sneak up?
2. Are all enemy sightlines inside one defender's view?
3. Does the defender have height?

Smash's ban reasons point the same way. Stages that allow extreme camping, "caves of life" where fighters survive far too long, or walls that enable infinite combos get banned.

## Application to Smash Universe
**Audit table (fill one per map):**

| Spot | Utility (0 to 3) | Cost to reach (0 = free, 3 = hard) | Approaches | Height | Visible to all? | Verdict |
|---|---|---|---|---|---|---|
| e.g. Daily Planet roof | 3 (sees the whole boulevard) | 1 (single stair) | 1 | yes | yes | **dominant, fix** |

**Verdict rules (proposal):**
- Utility ≥ 2, cost ≤ 1 and fewer than 2 approaches: **fix**. Add an approach (Zip pole, second stair, a drop-in from a higher roof) or reduce utility (block part of the view with signage or a water tower).
- Any pocket where a fighter can't be reached by ground melee (a ledge only flyers reach): **fix** unless it's an intentional flyer perch with no view of the main lanes.
- Any corner where knockback combos can pin someone against two walls: **review** with track K for wall-combo loops (the SMASH version of an infinite).
- A heal or pickup location, if added: never in a spot with fewer than 3 approaches.

**SMASH specifics:**
- Flyers can reach roofs that ground heroes can't. Every flyable roof that overlooks a pocket needs a ground route (stairs or Zip).
- Speedster laps: a perfect loop with no obstacles lets blur-tier heroes kite forever. Add a small break, such as a kiosk or pillar, on long loops.
- Bots: ArenaBotBrain should be able to path to every audited spot. If bots can't reach it, humans will camp it against bots.

## Failure checklist
- [ ] Any roof with one access route that overlooks a pocket.
- [ ] An unreachable-by-ground perch that overlooks main lanes.
- [ ] A two-wall corner that enables endless wall combos.
- [ ] A long frictionless loop that enables endless kiting.
- [ ] A spot bots can't navigate to.

## Sources (what was read)
- The Level Design Book, [Map balance](https://book.leveldesignbook.com/process/combat/balance): utility, cost and information; dominant strategy; tactical position heuristics.
- SmashWiki, [Stage legality](https://www.ssbwiki.com/Stage_legality) and [Camping](https://www.ssbwiki.com/Camping): ban reasons and types of camping. A lead.
- Vault: [Arena AI](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Arena%20AI.md).

## Evidence limits
- The audit is a method. No SMASH map has been audited with it yet.

## Next exercise
Run the audit on Metropolis using top-down and roof screenshots. List every "fix" spot with a proposed change, for the owner to review.

Related: [05 Sightlines and ranged versus melee balance](05%20Sightlines%20and%20ranged%20versus%20melee%20balance.md) · [07 Verticality and floor planes](07%20Verticality%20and%20floor%20planes.md) · [14 Symmetry and balance for FFA and 2v2](14%20Symmetry%20and%20balance%20for%20FFA%20and%202v2.md) · [INDEX](INDEX.md)
