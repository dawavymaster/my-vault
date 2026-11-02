---
title: Symmetry and balance for FFA and 2v2
tags: [maps, balance, symmetry, fairness, research, track-n]
date: 2026-10-25
---
# Symmetry and balance for FFA and 2v2

## Purpose
Choose the right symmetry for each SMASH mode. Know when a map should be mirrored, rotated or deliberately asymmetric, and how fairness differs from mathematical balance.

## Mechanism (own words)
The Level Design Book:
- **Bilateral symmetry** (mirror or 180-degree rotation) is the most common balancing tool. It feels artificial unless the art pass makes the two halves different.
- **Radial symmetry** (copy and rotate several times) suits more than two sides but is rare, because most games have two teams.
- **Asymmetric balance** trades different strengths against each other.
- **Fairness** is the players' perception of balance, and the book advises putting fairness above perfect balance.
- **Side switching**, as in sports halftimes, makes a lopsided map fair across a match.
- Competitive PvP maps should aim for near 50 % win rates per side.

Smash's legality system shows another layer:
- **Neutral stages** give no meaningful edge to any character.
- **Counterpicks** give a slight edge and are allowed only after game 1.
- **Banned stages** give extreme edges.

## Application to Smash Universe
| Mode | Symmetry (proposal) | Why |
|---|---|---|
| FFA (6) | **Radial or rotational (4-fold) structure, asymmetric dressing** | No sides exist. Every spawn should have a similar path to the centre. Metropolis's four quadrants around a central roundabout already fit this |
| 2v2 | **180-degree rotational symmetry** of layout, with different landmarks per half | Equal routes per team; the halves look different so players know which side they're on |
| Duel / ranked (if added) | Mirror symmetry, minimal hazards | Closest to a Smash "neutral" |
| Bot-only rounds | any | The owner added random released maps for bot rounds; balance matters less |

**Make symmetric layouts feel natural:**
- Rotate the layout but not the buildings. The Daily Planet sits in one quadrant and LexCorp in the opposite one, with similar footprints and cover counts.
- Match "gameplay mass" (cover count, roof access, pocket size) per quadrant within ±1 piece. Let decoration differ freely.
- Keep landmarks unique per quadrant so players can name where they are (see [15](15%20Landmarks%20callouts%20and%20orientation.md)).

**Fairness checks:**
- Spawn-to-centre walking time per spawn within ±15 %.
- Sun direction: one side of the map faces into a low sun, which can glare (ClockTime 16.4 in Kahndaq). Keep SunRays and Glare moderate, so the east-facing team isn't blinded (see [44](44%20SunRays%20and%20DepthOfField%20in%20gameplay%20and%20cinematics.md)).
- Lighting fairness: no quadrant noticeably darker than the others.

## Failure checklist
- [ ] Spawn-to-centre times differing by more than 15 %.
- [ ] One quadrant with roof access and another without.
- [ ] Identical-looking halves, so players can't tell sides apart.
- [ ] Low sun and glare aimed down a main lane.
- [ ] One quadrant much darker than the rest.

## Sources (what was read)
- The Level Design Book, [Map balance](https://book.leveldesignbook.com/process/combat/balance): read the symmetry, fairness and match design sections.
- SmashWiki, [Stage legality](https://www.ssbwiki.com/Stage_legality): the neutral, counterpick and banned categories.
- Vault: [Metropolis](../../SMASH%20Maps/Metropolis.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (bot rounds random maps 2026-10-24).

## Evidence limits
- No win-rate data exists per spawn or side in SMASH. The ±15 % threshold is a proposal.

## Next exercise
Compute walking time from each Metropolis spawn to the roundabout using bot pathing, and compare the results.

Related: [09 Spawn safety](09%20Spawn%20safety%20and%20spawn%20placement.md) · [13 Camping spots audit](13%20Camping%20spots%20and%20dominant%20positions%20audit.md) · [21 Stage legality as a map rubric](21%20Stage%20legality%20as%20a%20map%20rubric.md) · [INDEX](INDEX.md)
