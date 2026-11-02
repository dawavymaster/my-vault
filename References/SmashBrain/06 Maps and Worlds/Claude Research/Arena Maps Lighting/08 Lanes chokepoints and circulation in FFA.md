---
title: Lanes, chokepoints and circulation in FFA
tags: [maps, circulation, lanes, chokepoints, layout, research, track-n]
date: 2026-10-25
---
# Lanes, chokepoints and circulation in FFA

## Purpose
Lay out routes so a 6-fighter free-for-all keeps flowing. Fighters should meet often, be able to escape a 2v1, and never get trapped in a dead end.

## Mechanism (own words)
- **Circulation** is the in-between space that links areas (halls, stairs, alleys). The Level Design Book separates:
  - primary vs secondary,
  - horizontal vs vertical,
  - diegetic (how characters in the fiction would use it) vs formal (how the shape plays).
- **Lanes** are formal primary circulation. Most multiplayer maps use 1 to 3, because too many lanes with no hierarchy turns the map into a maze where players miss each other. Lanes should feel different from each other.
- **Chokepoints** bound territories. The book suggests 3 to 4 spread across a PvP map, at most one per lane, with no single spot covering all of them.
- **Three-lane layout.** Roblox's laser-tag tutorial adds cross lanes that link the primary lanes. Where cross lanes meet the middle lane you get **combat pockets** with the most fighting. Pockets should have at most three entrances, to avoid choice overload. Coverless cross lanes are transitional spaces that discourage loitering.

## Application to Smash Universe
SMASH FFA isn't a team-lane game. It's a scramble, so circulation should create **meeting pockets** and **escape loops** rather than front lines.

**Pocket-and-loop layout (proposal):**
1. **Two or three focal pockets** (plazas 60 to 100 studs across) per map, such as the Metropolis roundabout and two quadrant plazas.
2. **Loops, not trees:** every pocket links to at least two others by different routes. You can always run in a circle, which lets a beaten fighter disengage. Dead ends trap players in a 2v1 and feel unfair in FFA.
3. **Two to three exits per pocket**, matching the tutorial's limit. Fewer causes bottlenecks; more spreads fights too thin.
4. **Route hierarchy:** one wide boulevard (14 to 28 studs) as the main lane, narrow alleys (10 to 14) as secondary routes, and interiors or roofs as optional third routes.
5. **Chokepoints** are short (under 15 studs long) and sit between pockets, never inside them. A long narrow corridor in FFA is a grinder where whoever enters loses.
6. **2v2 mode:** lean towards three lanes from each team's spawn side, with the middle pocket as the main engagement point.

**Existing maps:**
- Metropolis has a cross of 28-wide roads plus a roundabout (strong primary lanes) and four quadrants. Check the quadrant interiors for loops.
- Kahndaq's walled square with two-exit buildings already supports loops.
- Watchtower's ring is one continuous loop. Add cut-throughs, otherwise it's a pure chase track.

## Failure checklist
- [ ] Any dead-end alley or room with a single entrance in FFA.
- [ ] A pocket with only one way in.
- [ ] A long (over 30 studs) narrow corridor between pockets.
- [ ] Every route crossing one central point, so one fighter can cover them all.
- [ ] Lanes that look identical, so players can't tell which route they're on.
- [ ] Ring maps without cut-throughs.

## Sources (what was read)
- The Level Design Book, [Circulation](https://book.leveldesignbook.com/process/layout/flow/circulation): read in full.
- The Level Design Book, [Map balance](https://book.leveldesignbook.com/process/combat/balance): chokepoints, territory.
- Roblox, [Greybox your environment](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/greybox-your-environment): three-lane layout, cross lanes, combat pockets with at most three entrances.
- Vault: [Metropolis](../../SMASH%20Maps/Metropolis.md), [Watchtower](../../SMASH%20Maps/Watchtower.md), [Egyptian Village](../../SMASH%20Maps/Egyptian%20Village.md).

## Evidence limits
- The pocket-and-loop structure is adapted from lane-shooter guidance to a brawler. It hasn't been validated in SMASH.

## Next exercise
Draw a bubble diagram of Metropolis (pockets as circles, routes as lines). Mark every node with fewer than two connections.

Related: [01 Arena size versus player count](01%20Arena%20size%20versus%20player%20count.md) · [17 Layout process from parti to blockout](17%20Layout%20process%20from%20parti%20to%20blockout.md) · [Route choices with distinct costs and information](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Route%20choices%20with%20distinct%20costs%20and%20information.md) · [INDEX](INDEX.md)
