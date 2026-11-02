---
title: Arena size versus player count
tags: [maps, arena, layout, metrics, research, track-n]
date: 2026-10-25
---
# Arena size versus player count

## Purpose
Pick a playable area that suits the number of fighters in a mode (6-slot FFA, 2v2, duels), so fights start quickly, nobody wanders for long, and there's still room to escape, reset and use ranged X/C/V moves.

## Mechanism (own words)
Arena size is really a time problem. The two numbers that matter are **time to first contact** after a spawn and **time to re-engage** after a knockback or escape. Both are distance divided by movement speed, so the same map can feel cramped in one game and empty in another.
- Platform fighters make the link explicit. Brawlhalla ships most maps in a Small variant for 1v1 and a Standard (sometimes Big) variant for 2v2 and free-for-all, and its lobby "Auto" map set changes the pool with the player count. The geometry idea stays the same and only the scale changes.
- Smash Ultimate's Small Battlefield removes the top platform and pulls the remaining two closer together. The competitive community welcomed it because legal lists had drifted towards large, open stages, which favour running away.
- The Level Design Book's map balance chapter adds the idea of territory. Bigger maps hold more territory per player, and that rewards camping and rotation. Smaller maps force contact.
- Spread matters as much as total area. One big empty plaza plays smaller than its size suggests, because everyone sees everyone. A warren of alleys plays larger because sightlines break.

## Application to Smash Universe
SMASH sprint is 26 studs/s (walk 16; the Q dash covers 16 studs in 0.2 s). See [Movement and speed tiers](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Movement%20and%20speed%20tiers.md).

Current arenas, gross area:

| Map | Playable shape | Gross area (studs²) | Players (FFA) | Gross area per fighter | Edge-to-edge at sprint |
|---|---|---|---|---|---|
| Metropolis | square ±182 | 132,500 | 6 | ~22,000 | 364 / 26 = 14 s |
| Kahndaq (1.2x) | square about ±177 | 125,300 | 6 | ~20,900 | 13.6 s |
| Safehouse | radius 150 | 70,700 | 6 | ~11,800 | 11.5 s |
| Watchtower ring | r 130.5 to 195 | 66,000 | 6 | ~11,000 | ~1,020-stud loop around the ring |
| Old Egyptian | radius 143 | 64,200 | 6 | ~10,700 | 11 s |

**Proposed working band (untested):**
- **6-fighter melee FFA:** 8,000 to 15,000 walkable studs² per fighter. Measure walkable floor, not the bounding square: buildings you can't enter don't count. Then check time-to-contact from every spawn: 4 to 8 s at sprint to reach the nearest likely fight.
- **2v2:** about 70 % of the FFA area, with two clear lanes and a middle.
- **Duel / training:** 80 to 140 studs across. That gives 3 to 5 s edge-to-edge, close to a platform fighter's Small variant.

Metropolis and Kahndaq sit above the band because they are full city blocks. They can still work if you add **pockets**: two or three focal plazas linked by short routes, so contact happens there instead of across the whole square. Older owner feedback asking bots to "sprint and stay active searching for fights" fits a map that runs large. That link is an inference, not a measurement.

A scaled variant (a "small Metropolis" boundary for 2 or 3 players) is a cheaper experiment than new geometry: it only needs a second barrier ring and spawn set. This is a proposal only; no live change is authorised.

## Failure checklist
- [ ] Measured the bounding box instead of the walkable floor.
- [ ] Time to first contact over 10 s for a typical spawn.
- [ ] A spawn that sees a fight within 2 s (see [09 Spawn safety](09%20Spawn%20safety%20and%20spawn%20placement.md)).
- [ ] One giant open plaza where ranged heroes dominate.
- [ ] Map shrunk below the volume that ultimate cutscenes and knockback need (G ultimates need clear space).
- [ ] No variant for low player counts, so 2 humans plus bots feel lost.

## Sources (what was read)
- Brawlhalla Wiki: [Maps](https://brawlhalla.wiki.gg/wiki/Maps), [Map Set](https://brawlhalla.wiki.gg/wiki/Map_Set), [Terminus](https://brawlhalla.wiki.gg/wiki/Terminus), [Mammoth Fortress](https://brawlhalla.wiki.gg/wiki/Mammoth_Fortress). Read the raw wikitext for the size variants and which mode each serves. Fan wiki, so treat it as a lead.
- SmashWiki, [Small Battlefield](https://www.ssbwiki.com/Small_Battlefield): read the overview and legality sections. Fan wiki, a lead.
- The Level Design Book, [Map balance](https://book.leveldesignbook.com/process/combat/balance): read the territory and map control sections.
- Vault: [Metropolis](../../SMASH%20Maps/Metropolis.md), [Egyptian Village](../../SMASH%20Maps/Egyptian%20Village.md), [Watchtower](../../SMASH%20Maps/Watchtower.md), [Safehouse](../../SMASH%20Maps/Safehouse.md), [Match flow](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Match%20flow.md).

## Evidence limits
- The band is a proposal built from movement maths and genre analogies. There is no SMASH playtest data behind it.
- Walkable area was not measured on any map.

## Next exercise
In Studio (read-only), raycast a 4-stud grid over each arena to count walkable cells. Record walkable area per fighter, then log time-to-first-contact over 10 bot rounds.

Related: [02 R6 movement metrics grid](02%20R6%20movement%20metrics%20grid.md) · [08 Lanes, chokepoints and circulation in FFA](08%20Lanes%20chokepoints%20and%20circulation%20in%20FFA.md) · [23 Brawlhalla map sizes and moving platforms](23%20Brawlhalla%20map%20sizes%20and%20moving%20platforms.md) · [INDEX](INDEX.md)
