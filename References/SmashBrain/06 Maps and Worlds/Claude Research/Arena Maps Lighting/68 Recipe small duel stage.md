---
title: Recipe - small duel stage
tags: [recipe, layout, duels, competitive, maps, research, track-n]
date: 2026-10-25
---
# Recipe: small duel stage

## Purpose
An exact layout recipe for a standard 1v1 "arena form": one geometry reused inside every big SMASH map, Battlefield-form style, so duel skills transfer and only the art changes.

## Mechanism (own words)
- **Smash's Battlefield forms** keep one layout across all stage art.
- **Small Battlefield** shows that smaller, simpler layouts were wanted for competitive 1v1.
- **Brawlhalla** ships Small variants for 1v1.
- **The Level Design Book:** symmetry for fairness, with a mix of short and long sightlines tuned by cover.

## Application to Smash Universe
**Geometry (map-local, centred at (0, 0); Y = floor):**

| Element | Position (X, Z) | Size (W × H × D) | Notes |
|---|---|---|---|
| Floor | centre | 120 × 1 × 120 | calm material from the host map |
| Central dais | (0, 0) | 24 × 3 × 24, ramps 8 wide on all four sides (12 long) | slight height edge, contested from four directions |
| Pillars (4) | (±32, ±32) | octagonal, 6 wide × 8 tall | beam breaks and pillar dances |
| Low walls (2) | (0, ±46) | 18 × 3 × 2 | vaultable; block ground projectiles |
| Low walls (2) | (±46, 0) | 2 × 3 × 18 | rotationally symmetric set |
| Spawns (2) | (−48, −48) and (48, 48) | — | face the centre; a pillar sits between each spawn and the dais |
| Barrier | square at ±70 | ForceField walls + ceiling at Y 45 | 10-stud buffer beyond the floor edge ([10](10%20Edges%20boundaries%20and%20out-of-bounds.md)) |

**Measurements:**
- Spawn-to-spawn ≈ 136 studs diagonal, about 5.2 s at sprint 26 (inside the 3 to 5 s duel band once you allow the diagonal path).
- Spawn to dais edge ≈ 50 studs ≈ 2 s.
- Longest clear sightline: floor edge to floor edge past the pillars ≈ 120 studs. Every lane passes at least one pillar or wall within 40 studs.

**Lighting:**
- Inherits the host map's zone preset unchanged ([22](22%20Competitive%20variants%20and%20hazard%20toggles.md)).
- Add 4 shadowless SpotLights from the pillar tops pointing down at the dais edges (Angle 80, Range 40, Brightness 1.2, map key colour) so the dais rim reads (the Smash ledge-lighting idea).

**Rules:**
- Hazards and interactables off (map attribute toggle).
- No props on the floor except the listed geometry.
- Dressing (banners, statues, backdrop) only outside the barrier.
- Same geometry in every host map. Only materials and trims change.

**Host map placements (proposal):**

| Host | Location |
|---|---|
| Metropolis | the Centennial Circle roundabout; the Superman statue island stands in for the central dais (the island is radius 22, a little larger than the 24 × 24 dais footprint, so check sightlines) |
| Kahndaq | the temple forecourt |
| Gotham | a closed-off plaza |
| Watchtower | the core hall floor |

Decide per map with the owner. Wherever a central landmark replaces the dais, keep its footprint close to 24 × 24.

## Failure checklist
- [ ] Geometry differing between hosts.
- [ ] A spawn with a direct sightline to the other spawn.
- [ ] Barrier closer than 10 studs.
- [ ] Hazards active in duels.
- [ ] Host decoration inside the arena.

## Sources (what was read)
- SmashWiki: [Battlefield form](https://www.ssbwiki.com/Battlefield_form) and [Small Battlefield](https://www.ssbwiki.com/Small_Battlefield).
- Brawlhalla Wiki: [Maps](https://brawlhalla.wiki.gg/wiki/Maps) and [Map Set](https://brawlhalla.wiki.gg/wiki/Map_Set).
- The Level Design Book: [Map balance](https://book.leveldesignbook.com/process/combat/balance) and [Cover](https://book.leveldesignbook.com/process/combat/cover).
- Vault: [Duels](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Duels.md).

## Evidence limits
- The layout is a geometric proposal that hasn't been playtested.
- The duel mode's current arena handling wasn't checked.

## Next exercise
Block out this arena in a scratch place with primitives and run 10 bot duels. Log time-to-first-hit and win rate per spawn (target close to 50/50).

Related: [22 Competitive variants](22%20Competitive%20variants%20and%20hazard%20toggles.md) · [14 Symmetry and balance](14%20Symmetry%20and%20balance%20for%20FFA%20and%202v2.md) · [21 Stage legality as a map rubric](21%20Stage%20legality%20as%20a%20map%20rubric.md) · [INDEX](INDEX.md)
