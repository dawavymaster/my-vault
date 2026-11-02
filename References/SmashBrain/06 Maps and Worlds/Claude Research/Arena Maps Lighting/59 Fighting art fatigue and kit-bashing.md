---
title: Fighting art fatigue and kit-bashing
tags: [maps, modular, variation, art-direction, research, track-n]
date: 2026-10-25
---
# Fighting art fatigue and kit-bashing

## Purpose
Keep reused SMASH assets from looking copy-pasted. The concern is the same buildings, props and textures appearing across quadrants and maps, which players notice over many rounds.

## Mechanism (own words)
**Joel Burgess (Bethesda): "art fatigue"**
- Players notice repetition when they spend long hours in a game.
- **Repeated clutter and detail props are noticed before repeated architecture**, especially from a player's point of view.
- Bethesda stopped copy-pasting fully dressed "warehouse" rooms and moved to more granular kits.
- Two more fixes:
  - Separate a kit's architecture from the identity of the space; don't tie a kit to one enemy type or story.
  - **Kit-bash**: mix kits (Dwarven halls plus ice caves) for an instant change of tone.

**Roblox tutorials**
- Vary modular pieces through alternate custom materials, swapped and tinted trims, grunge decals over tiling, and decorative props.
- Tileable textures must avoid distinctive features that reveal the repeat. Use organic tiling and decals.

**Duvall Drive**
- Kept trims clean and put heavy unique wear only on 1:1-mapped assets.

## Application to Smash Universe
SMASH players replay the same few maps (Metropolis and Kahndaq in the vote, plus bot rounds), so fatigue builds fast.

**Rules (proposal):**
1. **Unique-prop budget per pocket:** each pocket gets 1 to 3 props seen nowhere else on the map, such as a news van at the Daily Planet or a specific café. Generic props (bins, benches, lamps) can repeat freely because they're instanced and players read them as infrastructure.
2. **Don't repeat clutter clusters.** Never paste the same arrangement of boxes, litter or crates in two places. Rearrange, re-tint or drop pieces. Clusters are what players spot first.
3. **Quadrant identity through trims and tints:** the same Metro Deco kit with a bronze trim in one quadrant and a patina-green trim in another, plus different awning tints and signage. Geometry is shared, look is distinct.
4. **Kit-bashing for new maps:**
   - Gotham Brick + Metro Deco gives a "Gotham financial district" variant.
   - Kahndaq Sandstone + Themyscira marble gives an "ancient ruins" arena.
   - Cheap variety that still needs metric checks ([03](03%20Building%20metrics%20for%20SMASH%20arenas.md)) and art-direction approval.
5. **Grunge decals sparingly:** 1 to 3 per large wall, rotated and scaled, low contrast. Decals cost draw calls ([51](51%20Draw%20calls%20and%20instancing%20for%20map%20kits.md)).
6. **Organic tiling** on MaterialVariants for large surfaces ([48](48%20MaterialVariants%20overrides%20and%20Material%20Generator.md)).
7. **Owner's taste check:** Metropolis must stay clean (no grime or graffiti), so variation there comes from materials, signage and props, not dirt. Kahndaq wants grit, but with calm, uniform ground.

## Failure checklist
- [ ] The same clutter cluster visible twice from one spot.
- [ ] Every quadrant using identical trim colours.
- [ ] Distinctive features in a tiling texture.
- [ ] Grime added to Metropolis "for variation".
- [ ] Kit-bashed areas skipping metric and art-direction checks.
- [ ] Decals multiplying draw calls on mobile.

## Sources (what was read)
- Joel Burgess, [Skyrim's Modular Approach to Level Design](http://blog.joelburgess.com/2013/04/skyrims-modular-level-design-gdc-2013.html): the art fatigue, clutter-vs-architecture and kit-bashing sections.
- Roblox, [Assemble modular environments](https://create.roblox.com/docs/tutorials/use-case-tutorials/modeling/assemble-modular-environments): customisation and reducing visible repetition.
- Roblox, [Develop polished assets](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/develop-polished-assets): tileable texture rules.
- Roblox, [Materialize the world](https://create.roblox.com/docs/resources/the-mystery-of-duvall-drive/materialize-the-world): clean trims vs 1:1 wear.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [Clutter clusters that leave movement and target silhouettes clear](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Clutter%20clusters%20that%20leave%20movement%20and%20target%20silhouettes%20clear.md).

## Evidence limits
- These are adapted principles. No SMASH repetition audit exists.

## Next exercise
From the 8 gameplay views of Metropolis, list any prop cluster or facade that appears twice in one view.

Related: [58 Modular kit design](58%20Modular%20kit%20design%20for%20Roblox%20maps.md) · [47 SurfaceAppearance PBR](47%20SurfaceAppearance%20PBR%20emissive%20and%20trim%20sheets.md) · [34 Palette limits](34%20Palette%20limits%20and%20accent%20rules%20per%20map.md) · [INDEX](INDEX.md)
