---
title: Competitive variants and hazard toggles
tags: [maps, smash, variants, competitive, duels, research, track-n]
date: 2026-10-25
---
# Competitive variants and hazard toggles

## Purpose
Get more value out of each detailed SMASH map by offering a calmer, standardised variant for duels or a future ranked mode, the way Smash offers Battlefield and Omega forms.

## Mechanism (own words)
- **Smash Ultimate forms:** every stage has a **Battlefield form** (one main platform with three soft platforms in a triangle, matching Battlefield's size and shape) and an **Omega form** (flat, like Final Destination). Sakurai said all Battlefield forms would be identical except for music and visuals, so stages whose walls reached the lower blast zone were reshaped. Most forms are then treated as equivalent to Battlefield in tournaments. A few are still banned for the 2D effect, framerate, hidden traps, camera angle or a lower ceiling.
- **Hazard toggle:** a global setting regardless of player count.
- **Brawlhalla:** the same map idea ships in Small and Standard sizes for different modes.

The pattern is the same in both: **separate the look from the layout.** Players get variety in art while competitive play keeps a known geometry.

## Application to Smash Universe
SMASH has [Duels](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Duels.md) and modes picked by vote. **Variant proposal:**
1. **"Arena form" per map:** a fenced 120 × 120 stud section of an existing map (for example, the Metropolis roundabout plaza) with:
   - a standard cover layout: 4 pillars at the quadrant points, two low walls, one central landmark;
   - fixed spawns;
   - no hazards or interactables;
   - the map's own lighting and dressing.
   It reuses the map's art, costs little and gives duels a fair space. It works as a second barrier ring and spawn set inside the existing map.
2. **Hazard and interactable toggle:** one server setting (an attribute on the map model) read by every hazard script. Off for duels and ranked, on for casual FFA.
3. **Standard duel geometry:** the same pillar and wall pattern in every arena form, so skills transfer between maps. Only the art changes, as with Battlefield forms.
4. **Ban list analogue:** the [21 rubric](21%20Stage%20legality%20as%20a%20map%20rubric.md) decides which full maps are allowed in any competitive queue.
5. **Lighting:** keep the full map's preset. Never brighten or darken the variant separately, because players learn the read of a map.

## Failure checklist
- [ ] The variant needs new art; it should reuse the map.
- [ ] Hazard scripts that ignore the toggle.
- [ ] Arena forms that differ in layout between maps, so skills don't transfer.
- [ ] Arena form placed where the backdrop shows void or streaming gaps.
- [ ] A variant lighting preset that differs from the full map.

## Sources (what was read)
- SmashWiki, [Battlefield form](https://www.ssbwiki.com/Battlefield_form): read the definition, Sakurai's E3 2018 statement as quoted there, and legality notes.
- SmashWiki, [Stage hazard](https://www.ssbwiki.com/Stage_hazard): the toggle.
- Brawlhalla Wiki, [Maps](https://brawlhalla.wiki.gg/wiki/Maps): size variants.
- Vault: [Duels](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Duels.md), [Match flow](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Match%20flow.md).

## Evidence limits
- This is a design proposal. Whether duels use full maps today wasn't checked in code, and no change is authorised.

## Next exercise
Sketch the Metropolis roundabout arena form on a top-down screenshot (120 × 120 square, pillar positions) and check it against notes 03, 04 and 13.

Related: [21 Stage legality as a map rubric](21%20Stage%20legality%20as%20a%20map%20rubric.md) · [68 Recipe small duel stage](68%20Recipe%20small%20duel%20stage.md) · [11 Stage hazards that stay fair](11%20Stage%20hazards%20that%20stay%20fair.md) · [INDEX](INDEX.md)
