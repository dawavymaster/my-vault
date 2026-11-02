---
title: Recipe - Watchtower orbital deck
tags: [recipe, lighting, watchtower, space, preset, maps, research, track-n]
date: 2026-10-25
---
# Recipe: Watchtower orbital deck

## Purpose
An exact starting preset for the Watchtower ("Earthlight Orbital"): hard space sunlight, lifted shadows, an Earth fill, no atmosphere, and readable deck values, plus layout fixes for the ring deck.

## Mechanism (own words)
- Space has no air, so all depth comes from value and scale.
- One hard sun, a cool ambient standing in for the Earth's bounce, high environment specular for metal, and a few shadowless SurfaceLights to lift the deck.
- A space skybox with the Earth aligned below the horizon.

## Application to Smash Universe
**Existing state (vault):**
- Deck elevation 1800, ArenaRadius 210.
- Ring from 130.5 to 195 (64.5 wide).
- 8 orbital spawns.
- ClockTime 0, AmbientTint cool blue.

**Lighting (zone preset):**

| Property | Value |
|---|---|
| ClockTime | 9.0 (tune with latitude until the sun is 35 to 50 degrees above the deck) |
| GeographicLatitude | 60 |
| Brightness | 3.0 |
| Ambient | (36, 42, 52) |
| OutdoorAmbient | (48, 58, 74) |
| ColorShift_Top | (245, 245, 255) |
| ColorShift_Bottom | (20, 40, 70) (Earth bounce) |
| EnvironmentDiffuseScale | 0.3 |
| EnvironmentSpecularScale | 0.9 |
| ExposureCompensation | -0.1 |
| ShadowSoftness | 0.1 |

**Atmosphere:** remove from the zone, or set Density 0 and Haze 0 while in the Watchtower zone.

**Sky:**
- Custom space skybox with stars and the Earth (moderation-checked).
- SkyboxOrientation set so the Earth sits below the deck horizon on the observation side.
- CelestialBodiesShown true, SunAngularSize 12, StarCount 3000.
- **Clouds:** Enabled false in this zone. **GlobalWind:** (0, 0, 0) in this zone.

**Post-effects:**

| Effect | Settings |
|---|---|
| Bloom | Intensity 0.3, Size 20, Threshold 1.5 |
| ColorCorrection | Brightness 0, Contrast 0.08, Saturation 0, TintColor (248, 250, 255) |
| SunRays | disabled |

**Local lights:**

| Light | Settings |
|---|---|
| Deck edge uplights | SurfaceLight on the rail base facing up and in: Range 24, Brightness 0.8, Color (190, 215, 255), Shadows false. One every 24 studs around the outer rail (about 50) |
| Core hall | SpotLights Face Bottom, Angle 80, Range 50, Brightness 2, Color (240, 245, 255). 4 with Shadows true over the central floor |
| Observation window accent | SurfaceLight Range 30, Brightness 1, Color (255, 170, 110) (Earth sunrise warm accent) |

**Layout fixes (proposal):**
- Add 3 to 4 cut-throughs across the ring (bridges over the core gap) so it isn't a pure chase loop ([08](08%20Lanes%20chokepoints%20and%20circulation%20in%20FFA.md)).
- Pillars or bulkheads every ~40 studs of ring arc as beam breaks.
- Railing plus barrier at the outer edge. Confirm the out-of-bounds catch below the deck ([10](10%20Edges%20boundaries%20and%20out-of-bounds.md)).

**Deck materials:**
- Dark grating (luma 50 to 80) in the fight band so all costumes read.
- White panels on walls (luma 150 to 180).
- Brushed metal trims.

**Acceptance checks:**
- Shaded deck areas not below luma 15 to 25.
- The Earth doesn't bloom.
- Dummies read against the dark grating (white and gold easily; check the black dummy against the white wall panels).

## Failure checklist
- [ ] A default Atmosphere hazing space blue.
- [ ] Black shadows hiding fighters.
- [ ] Earth or sun bloom flooding the frame.
- [ ] Ring without cut-throughs.
- [ ] No fall catch below the deck.
- [ ] Uplights casting shadows (50 shadowed lights).

## Sources (what was read)
- Builds on notes [31](31%20Space%20and%20orbital%20art%20direction.md), [40](40%20Sky%20skybox%20and%20celestial%20bodies.md), [45](45%20Local%20lights%20range%20120%20and%20shadow%20cost.md) and [46](46%20Environment%20diffuse%20and%20specular%20scale.md), with their sources ([Skyboxes](https://create.roblox.com/docs/environment/skybox), [Atmospheric effects](https://create.roblox.com/docs/environment/atmosphere), [Light sources](https://create.roblox.com/docs/effects/light-sources), [Global lighting](https://create.roblox.com/docs/environment/lighting)).
- Vault: [Watchtower](../../SMASH%20Maps/Watchtower.md).

## Evidence limits
- Untested values. ClockTime and latitude must be tuned by eye for the sun angle.
- The current Watchtower preset wasn't read.

## Next exercise
Tune ClockTime and latitude in a scratch copy until the sun sits about 40 degrees up, offset from the main spawn view. Record the pair.

Related: [31 Space and orbital art direction](31%20Space%20and%20orbital%20art%20direction.md) · [69 Lighting preset as data](69%20Lighting%20preset%20as%20data%20and%20audit%20script.md) · [08 Lanes chokepoints and circulation](08%20Lanes%20chokepoints%20and%20circulation%20in%20FFA.md) · [INDEX](INDEX.md)
