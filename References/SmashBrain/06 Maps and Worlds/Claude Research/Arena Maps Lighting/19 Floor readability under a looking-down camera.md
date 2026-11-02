---
title: Floor readability under a looking-down camera
tags: [maps, ground, readability, materials, lighting, research, track-n]
date: 2026-10-25
---
# Floor readability under a looking-down camera

## Purpose
Treat the ground as the main background behind every fighter. A third-person camera tilted slightly down sees floor behind the characters most of the time, so floor colour, value and pattern decide whether heroes and VFX read.

## Mechanism (own words)
- **Smash Ultimate (CEDEC notes):** platform edges and ledges were highlighted with lighting, even where it wasn't realistic, so players can see where they can stand or grab. Detail was concentrated near the fight area.
- **Valorant:** keeps neighbouring material values close, avoids harsh contrast, and keeps interiors from getting too dark, so agents stay visible.
- **Roblox modular tutorial:** reduce visible tiling by layering a grunge decal over tiling materials.
- **Roblox environmental-art tutorial:** distinctive elements in tileable textures (a big rock, a flower patch) reveal the repeat.
- **Level Design Book:** keep diffuse (albedo) textures roughly in the 50 to 100 % brightness range. Too-dark albedo makes faint light bounces and dark shadows whatever the lighting.

## Application to Smash Universe
Owner history: Kahndaq's ground was rejected for too many colours (rings, medallions, coloured borders, gold strips). The fix was a mostly uniform, dusty, sand-covered paving with dirt, grime, drifts and wear, and minimal pattern. The Batcave brief already says "light the floor, not the avatar". This note generalises both.

**Floor rules (proposal):**
1. **One base value per pocket.** The floor's average luma in gameplay screenshots sits in a middle band, about 90 to 150 out of 255 on sunny maps and 30 to 60 on night maps. Heroes' darkest and brightest costumes then both separate from it.
2. **Low-frequency variation only:** large patches of wear and dust (10 studs or more) instead of small high-contrast tiles. Tile seams and patterns must stay under about 15 luma steps of contrast.
3. **No saturated decoration in the fight zone.** Logos, coloured rings and medallions go to edges, walls or plaza borders, not where fighters stand. Ability VFX need a calm canvas.
4. **Edges get light, not paint.** Roof edges, ledges and drop-offs get a subtle lighter lip or rim light, in the Smash style, rather than a bright painted stripe.
5. **Tiling control:**
   - Use MaterialVariant with the **Organic** pattern where a material repeats over large areas (see [48](48%20MaterialVariants%20overrides%20and%20Material%20Generator.md)).
   - Use StudsPerTile large enough that one repeat is at least 16 studs.
   - Add 2 to 3 sparse grunge decals.
6. **Wet streets (Gotham):** puddle reflections help mood but can mirror bright signs into the fight zone. Keep street specular moderate (EnvironmentSpecularScale ~0.5 at night, see [46](46%20Environment%20diffuse%20and%20specular%20scale.md)) and keep neon colours away from hero ability hues.
7. **Albedo range:** paving albedo not below about 35 % even on night maps. Darkness comes from lighting, not black textures (see [35](35%20Night%20lighting%20that%20stays%20readable.md)).

## Failure checklist
- [ ] Coloured rings, logos or strips where fighters stand.
- [ ] Visible tiling at gameplay camera distance.
- [ ] Floor value close to a common costume value (black suits on black asphalt).
- [ ] Bright reflections of signs in fight lanes.
- [ ] Albedo textures painted very dark to "make night".
- [ ] Ledges indistinguishable from the floor below.

## Sources (what was read)
- Nintendo Everything, [CEDEC 2019 Ultimate art report](https://nintendoeverything.com/super-smash-bros-ultimate-devs-on-the-art-and-graphical-style-keeping-the-file-size-low-more/): ledge and platform lighting. A secondary report.
- Riot, [The Art of VALORANT Map Environments](https://playvalorant.com/en-us/news/dev/the-art-of-valorant-map-environments/): material values and contrast.
- Roblox: [Assemble modular environments](https://create.roblox.com/docs/tutorials/use-case-tutorials/modeling/assemble-modular-environments) (grunge decals), [Develop polished assets](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/develop-polished-assets) (tileable texture rules).
- The Level Design Book, [Lighting](https://book.leveldesignbook.com/process/lighting): albedo range advice.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (Kahndaq ground), [Batcave lighting brief](../../SMASH%20Maps/Batcave/07%20Lighting,%20atmosphere,%20colour%20script%20and%20audio.md), [Ground material variation without patchwork noise](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Ground%20material%20variation%20without%20patchwork%20noise.md).

## Evidence limits
- The luma bands are proposals extrapolated from the Batcave brief's luma table. They haven't been measured on the live maps.

## Next exercise
Sample floor luma in 9×9-pixel boxes from 8 gameplay-camera screenshots per map and compare with the bands. Flag pockets that fall outside them.

Related: [33 Value structure fighter versus background](33%20Value%20structure%20fighter%20versus%20background.md) · [04 Camera clearance](04%20Camera%20clearance%20for%20over-the-shoulder%20fighting.md) · [32 Kahndaq desert art direction](32%20Kahndaq%20desert%20art%20direction.md) · [INDEX](INDEX.md)
