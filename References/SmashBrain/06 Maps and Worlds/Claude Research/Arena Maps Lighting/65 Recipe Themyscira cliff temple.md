---
title: Recipe - Themyscira cliff temple
tags: [recipe, lighting, themyscira, layout, preset, maps, research, track-n]
date: 2026-10-25
---
# Recipe: Themyscira cliff temple

## Purpose
A complete starting recipe (layout plus lighting) for a possible future Themyscira arena, "Sargent Coast Marble". It shows how notes 01 to 19 and the lighting notes combine on a new map. This is research only; nothing is scheduled.

## Mechanism (own words)
- **Bright, warm Mediterranean light on marble** is the hardest readability case: white heroes on white stone.
- The recipe controls that with warm off-white albedo, matte marble, a slightly lower exposure, and darker sand and mosaic in the fight band.
- **Layout:** three pockets with different jobs (amphitheatre, colonnade, cliff terrace) in a loop.

## Application to Smash Universe
**Layout (see the notes on size, metrics and loops):**

| Element | Spec |
|---|---|
| Playable area | about 300 × 260 studs walkable → ~13,000 studs² per fighter at 6 ([01](01%20Arena%20size%20versus%20player%20count.md)) |
| Pocket A: Amphitheatre | ring of 80 studs diameter, sand floor (darker, luma ~110). Tiered seating at 4, 8 and 12 studs as the mezzanine plane, with 4 stair gaps |
| Pocket B: Colonnade | 120-stud lane, 14 wide, columns 6 diameter every 16 studs (beam breaks), open to a courtyard on one side (side approach for melee, [05](05%20Sightlines%20and%20ranged%20versus%20melee%20balance.md)) |
| Pocket C: Cliff temple terrace | 70 × 50 terrace, temple portico as full cover, the sea beyond. Barrier set 12 studs back from the cliff edge; terrain cliff continues below (no void) |
| Routes | A↔B via a grand stair (wide), B↔C via an olive-grove path (narrow, low walls), C↔A via a tunnel under the seating (12-stud ceiling, friction connector, [26](26%20Chill%20Out%20lessons%20friction%20rooms%20and%20power%20positions.md)) |
| Roof plane | temple roof at 30 studs, reachable by two Zip poles and flight; overlooks C only |
| Spawns | 8, in porch pockets between routes, ≥ 70 studs from pocket centres ([09](09%20Spawn%20safety%20and%20spawn%20placement.md)) |
| Landmarks | Athena statue on the cliff (global), amphitheatre arch (district), a fountain in the courtyard (local) |

**Lighting (zone preset):**

| Property | Value |
|---|---|
| ClockTime | 10.5 |
| GeographicLatitude | 38 |
| Brightness | 3.2 |
| Ambient | (90, 90, 88) |
| OutdoorAmbient | (140, 152, 165) |
| ColorShift_Top | (255, 245, 225) |
| ColorShift_Bottom | (0, 0, 0) |
| EnvironmentDiffuseScale | 0.55 |
| EnvironmentSpecularScale | 0.6 |
| ExposureCompensation | -0.1 |
| ShadowSoftness | 0.2 |

**Atmosphere:** Density 0.25, Offset 0.30, Color (200, 225, 240), Decay (255, 235, 205), Glare 0.2, Haze 1.0.

**Weather:** Clouds Cover 0.3, Density 0.2. GlobalWind (4, 0, 6). Terrain water beyond the barrier with water colour matched to the haze.

**Post-effects:**

| Effect | Settings |
|---|---|
| Bloom | Intensity 0.25, Size 18, Threshold 1.7 |
| ColorCorrection | Brightness 0, Contrast 0.04, Saturation 0.03, TintColor (255, 252, 246) |
| SunRays | Intensity 0.05, Spread 0.6 |

**Materials:**
- `MarbleThemysciraWarm` MaterialVariant: albedo around 85 % (not 100 %), roughness 0.6 to 0.7, Organic pattern.
- Mosaic borders at plaza edges.
- Terracotta roofs.
- Bronze statues (metalness 1, roughness 0.35).

**Interior (temple):** 2 SpotLights through roof openings (Angle 40, Range 60, Brightness 2, Shadows true), plus brazier PointLights as in the Kahndaq recipe.

**Acceptance checks:**
- Marble floor luma ≤ 190 at the gameplay camera.
- White and gold dummies ΔL ≥ 30 against the floor (the critical test).
- No specular glare streaks across the amphitheatre.
- The sea horizon blends into haze.

## Failure checklist
- [ ] Pure white marble.
- [ ] Glossy marble reflecting the sun.
- [ ] A cliff with the barrier at the edge (camera views over the drop show void).
- [ ] A colonnade with no side approach.
- [ ] Inscription textures without a moderation check.

## Sources (what was read)
- Builds on notes [30](30%20Themyscira%20art%20direction.md), [01](01%20Arena%20size%20versus%20player%20count.md) to [10](10%20Edges%20boundaries%20and%20out-of-bounds.md), [39](39%20Atmosphere%20recipes.md) and [48](48%20MaterialVariants%20overrides%20and%20Material%20Generator.md), with their sources (Wikipedia on Themyscira and the 2017 film; the Level Design Book; Roblox docs).

## Evidence limits
- Entirely hypothetical. No references were inspected and no blockout exists.

## Next exercise
Run steps 1 to 4 of the [layout process](17%20Layout%20process%20from%20parti%20to%20blockout.md) for this recipe in Figma, and check the bubble diagram for dead ends.

Related: [30 Themyscira art direction](30%20Themyscira%20art%20direction.md) · [17 Layout process](17%20Layout%20process%20from%20parti%20to%20blockout.md) · [33 Value structure](33%20Value%20structure%20fighter%20versus%20background.md) · [INDEX](INDEX.md)
