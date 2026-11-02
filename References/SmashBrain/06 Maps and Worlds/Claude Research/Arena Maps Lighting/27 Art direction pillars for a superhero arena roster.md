---
title: Art direction pillars for a superhero arena roster
tags: [maps, art-direction, pillars, crossover, research, track-n]
date: 2026-10-25
---
# Art direction pillars for a superhero arena roster

## Purpose
Set out the art pillars every SMASH map must share, so a crossover roster of 140+ heroes looks at home in every arena, and so each map's own art direction stays inside a common frame.

## Mechanism (own words)
**Roblox's environmental art curriculum**
- Start with an art style chosen up front and backed by a mood board.
- The style is the source of truth that tells players about the world, its mood and its tech level.

**The Smash Ultimate CEDEC notes**
- Many characters must exist in one world without looking out of place. The team adjusted *both* characters and stages to meet in the middle.

**Batman: The Animated Series**
- Its producers named a style ("Dark Deco": art deco plus film noir, painted light-on-dark on black paper, with a deliberately vintage palette).
- It simplified designs because animation was expensive.

**Superman: The Animated Series**
- Bruce Timm chose a "bright, futuristic, optimistic, ocean liner art deco" look as a fit for Superman's character.

A named style with a few concrete rules lets many artists produce one look.

## Application to Smash Universe
**Global pillars (proposal, for owner review):**
1. **"Comic-ish but realistic-ish."** This is the owner's UI direction (Inked Steel, 2026-10-12), applied to worlds:
   - Realistic lighting (LightingStyle Realistic) and PBR materials.
   - Shapes slightly chunky and simplified, to match blocky R6.
   - Stylised, readable values rather than photoreal grime.
2. **Heroes first.** Every map leaves the most saturation and contrast to the fighters and their VFX ([33](33%20Value%20structure%20fighter%20versus%20background.md)). Maps carry mood through fill light, atmosphere and silhouettes.
3. **Iconic and recognisable.** Each map has one global landmark from the source universe (Daily Planet globe, Bat-Signal, Sphinx, Earth from orbit). Real DC/Marvel branding is allowed; real-world brands are not.
4. **Detailed, sculpted, textured.** Owner rules: maps "as detailed as possible, textured"; smooth, sculpted Blender meshes, not blocky part-built props or flat sprites. Detail concentrates in the mid band and above head height ([25](25%20Valorant%20readability%20pipeline.md)).
5. **Complete world.** No void, everything loaded, a horizon from every viewpoint.
6. **No glare.** No blinding white, no heavy bloom, characters never glow from map lighting.
7. **Moderation-safe surfaces.** Signs, ads and posters with no links, hashtags, phone numbers or other banned content.

**Each map then adds a style card** (notes 28 to 32), always in this shape:
- one-line style name;
- 3 references;
- palette (5 to 7 swatches with hex);
- time of day;
- value key (light or dark map);
- landmark tiers;
- "do / don't" list.

| Map | Style name (proposal) |
|---|---|
| Metropolis | "Ocean-liner Deco Noon" (sunny optimism) |
| Gotham | "Dark Deco Rain" |
| Kahndaq | "Dust and Stone Dusk" |
| Watchtower | "Earthlight Orbital" |
| Themyscira (future) | "Sargent Coast Marble" |
| Batcave | (existing brief) "Violet Abyss Shafts" |

## Failure checklist
- [ ] A map with no written style card.
- [ ] Characters recoloured by map lighting.
- [ ] Photoreal grime or real-world brands creeping in.
- [ ] Map detail at fighter height, competing with VFX.
- [ ] A forbidden text texture.

## Sources (what was read)
- Roblox, [Develop polished assets](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/develop-polished-assets): choosing an art style, mood boards.
- Nintendo Everything, [CEDEC 2019 Ultimate art report](https://nintendoeverything.com/super-smash-bros-ultimate-devs-on-the-art-and-graphical-style-keeping-the-file-size-low-more/).
- Wikipedia, [Batman: The Animated Series](https://en.wikipedia.org/wiki/Batman:_The_Animated_Series) (Dark Deco) and [Superman: The Animated Series](https://en.wikipedia.org/wiki/Superman:_The_Animated_Series) (ocean-liner deco).
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [UI direction - Inked Steel](../../../11%20UI%20and%20UX/SMASH%20UI/UI%20direction%20-%20Inked%20Steel.md), [Rules](../../../99%20Vault%20Administration/Rules/INDEX.md) (moderation), track F [Art bible for SMASH](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/17%20Art%20bible%20for%20SMASH.md).

## Evidence limits
- The style names and pillar wording are proposals that need owner approval. They summarise existing owner rules plus outside practice.

## Next exercise
Turn the pillars into a one-page Figma art-bible sheet with a reference board per map, and get owner feedback.

Related: [28 Metropolis art direction](28%20Metropolis%20art%20direction.md) · [29 Gotham art direction](29%20Gotham%20art%20direction.md) · [34 Palette limits and accent rules](34%20Palette%20limits%20and%20accent%20rules%20per%20map.md) · [INDEX](INDEX.md)
