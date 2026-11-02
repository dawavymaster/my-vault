---
title: Sightlines and ranged versus melee balance
tags: [maps, sightlines, balance, ranged, research, track-n]
date: 2026-10-25
---
# Sightlines and ranged versus melee balance

## Purpose
Use the length of sightlines to balance blue (ranged) ability cards against red (close-up) ones. Neither archetype should own a whole map.

## Mechanism (own words)
- **What a sightline is.** The Level Design Book defines it as a channel of empty space through which a player could see another area. It's a tool players use when it's useful, not a guaranteed behaviour.
- **Mixing lengths.** Multiplayer maps mix long and short sightlines and use cover to tune how strong each one is. Team Fortress 2 community metrics show the idea in numbers: close range about 256 units, medium about 1024, long about 2048. Each weapon class gets space where it's strongest.
- **Camping.** A position becomes a camping spot when every possible enemy approach falls inside one defender's field of view, nothing can sneak up, and it has height.
- **Platform fighters.** SmashWiki's camping article notes that projectile users "camp" by keeping distance on stages where only some characters can reach certain areas.

## Application to Smash Universe
SMASH colours ability cards by type: blue = ranged, red = close-up, green = hold and release ([Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)). M1 combos are melee. Ranged X/C/V moves (beams, projectiles) are the "long weapons".

**Sightline length bands (proposal, at sprint 26):**

| Band | Length | Closing time at sprint | Who it favours |
|---|---|---|---|
| Brawl | < 30 studs | < 1.2 s | M1 and red cards |
| Skirmish | 30 to 80 studs | 1.2 to 3 s | Mixed; dash and Zip decide it |
| Lane | 80 to 150 studs | 3 to 6 s | Blue cards and beams |
| Vista | > 150 studs | > 6 s | Nobody should fight here; it's for orientation only |

**Rules:**
1. No point in a plaza should see more than about 150 studs of open lane. Break long avenues with a statue, a kiosk or a level change every 80 to 120 studs. Metropolis's Bessolo Boulevard and Siegel Avenue cross the whole square, and the roundabout statue is the break.
2. Every 80+ stud lane needs a **side door**: an alley or interior that lets a melee hero approach out of the line.
3. High positions with long sightlines (rooftops) must have **two or more** exposed approaches, so they're contested rather than safe (see [13](13%20Camping%20spots%20and%20dominant%20positions%20audit.md)).
4. Keep vistas (horizon, pyramids, skyline) for orientation, beyond the barrier.
5. Gotham's tight streets naturally favour melee and Metropolis's boulevards favour ranged. That's acceptable as map identity, as long as each map has at least one pocket of the opposite type.

## Failure checklist
- [ ] An open boulevard longer than 150 studs with no break.
- [ ] A rooftop reachable only by one ladder or stair that overlooks a plaza.
- [ ] Beam moves able to hit across the whole map.
- [ ] Every route into the centre exposed to the same high spot.
- [ ] A map made entirely of short sightlines, which makes blue cards useless.

## Sources (what was read)
- The Level Design Book: [Composition](https://book.leveldesignbook.com/process/blockout/massing/composition) (sightlines, vistas) and [Metrics](https://book.leveldesignbook.com/process/blockout/metrics) (TF2 combat ranges from community analysis).
- The Level Design Book, [Map balance](https://book.leveldesignbook.com/process/combat/balance): tactical position heuristics, camping spots.
- SmashWiki, [Camping](https://www.ssbwiki.com/Camping): read the overview and the projectile camping section. A lead.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (card colours), [Metropolis](../../SMASH%20Maps/Metropolis.md) (road layout).

## Evidence limits
- The bands are proposals. They don't account for per-hero projectile speed or range; those need data from track K or L.

## Next exercise
On a top-down Metropolis image, draw every sightline over 80 studs from the plazas. Count how many have a side approach.

Related: [06 Cover in a melee-first brawler](06%20Cover%20in%20a%20melee-first%20brawler.md) · [13 Camping spots audit](13%20Camping%20spots%20and%20dominant%20positions%20audit.md) · [Sightline corridors and cover that agree with queries](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Sightline%20corridors%20and%20cover%20that%20agree%20with%20queries.md) · [INDEX](INDEX.md)
