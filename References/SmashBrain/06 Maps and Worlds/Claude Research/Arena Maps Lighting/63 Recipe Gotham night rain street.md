---
title: Recipe - Gotham night rain street
tags: [recipe, lighting, gotham, night, preset, maps, research, track-n]
date: 2026-10-25
---
# Recipe: Gotham night rain street

## Purpose
An exact starting preset for Gotham ("Dark Deco Rain") that keeps the existing owner-approved darkness (Ambient 20,23,27; Exposure -0.2; Brightness 0.85). It adds the motivated floor pools, haze layering and third-hue accents that make black costumes readable without glowing characters.

## Mechanism (own words)
Paint on black: low ambient, a sky slightly brighter than the skyline, amber light pools on pocket floors, a cool moon rim, wet specular, and a muted violet third hue ([35](35%20Night%20lighting%20that%20stays%20readable.md)). Since the September 2025 change, local lights reach 120 studs, so fewer and larger lamps light each pocket.

## Application to Smash Universe
**Lighting (zone preset, close to the current values):**

| Property | Value |
|---|---|
| ClockTime | 0.5 |
| GeographicLatitude | 40 |
| Brightness | 0.85 (current) |
| Ambient | (22, 25, 32) (current is 20, 23, 27, a slight blue lift) |
| OutdoorAmbient | (30, 36, 48) |
| ColorShift_Top | (170, 200, 230) (moon rim) |
| ColorShift_Bottom | (0, 0, 0) |
| EnvironmentDiffuseScale | 0.25 |
| EnvironmentSpecularScale | 0.5 |
| ExposureCompensation | -0.2 (current; calibration range -0.3 to +0.1) |
| ShadowSoftness | 0.35 |
| GlobalShadows | true |

**Atmosphere:**

| Property | Value |
|---|---|
| Density | 0.40 |
| Offset | 0.10 |
| Color | (120, 130, 155) |
| Decay | (90, 90, 120) |
| Glare | 0 |
| Haze | 2.2 |

**Sky and weather:**
- Overcast night skybox with a faint orange-violet city glow on the horizon (moderation-checked, no billboard text).
- MoonAngularSize 16, StarCount 0, CelestialBodiesShown true.
- `Terrain.Clouds` disabled while in the Gotham zone (the skybox carries the overcast).
- GlobalWind (10, 0, -4).
- Rain: a client-side emitter around the camera with WindAffectsDrag. Modest density; follow track D's non-mesh rules and the overdraw budget in [55](55%20Transparency%20overdraw%20and%20foliage.md).

**Post-effects:**

| Effect | Settings |
|---|---|
| BloomEffect | Intensity 0.4, Size 24, Threshold 1.2 |
| ColorCorrectionEffect | Brightness -0.02, Contrast 0.1, Saturation -0.1, TintColor (240, 245, 255) |
| SunRaysEffect | disabled |
| DoF | none in gameplay |

**Local lights (per pocket, about 60 × 60 studs):**

| Light | Type | Settings | Count |
|---|---|---|---|
| Street lamp pool | SpotLight on the lamp head | Face Bottom, Angle 100, Range 70, Brightness 2.2, Color (255, 190, 120) | 3 per pocket; **1 with Shadows true**, others false |
| Lamp bulb glow | emissive SurfaceAppearance mask on the lamp mesh | EmissiveStrength 1.2, EmissiveTint (255, 200, 140) | per lamp |
| Neon sign spill | SurfaceLight on the sign face | Range 18, Brightness 1.2, Color (180, 120, 200), Angle 60, Shadows false | 1 or 2 per pocket, on walls above 8 studs |
| Window glow | emissive mask on facades | EmissiveStrength 0.6, tint (255, 214, 160) and some (150, 190, 230) | facades |
| Alley mouth frame | two SpotLights (focal frame, D6) | Range 40, Brightness 1.5, Angle 70, Color (255, 190, 120), Shadows false | per alley entrance |
| Bat-Signal | non-mesh Beam into the clouds (VFX) plus an emissive projector lens; optional SpotLight up, Range 120, Brightness 1, Shadows false | — | 1, global landmark |

**Acceptance checks:**
- Pocket floor luma 35 to 60 inside pools.
- Black dummy ΔL ≥ 20 against the floor behind it.
- The sky is brighter than the skyline silhouettes.
- No neon reflection in the main fight lane.
- At quality 2 (shadows off) the pockets still read.
- Count of scripts setting `.Range` above 60 confirmed ([45](45%20Local%20lights%20range%20120%20and%20shadow%20cost.md)).

## Failure checklist
- [ ] Ambient dropped below about 18 (black costumes vanish on phones).
- [ ] Every lamp casting shadows.
- [ ] Neon spill on the floor in fight lanes.
- [ ] Rain overdraw spikes during ultimates.
- [ ] GothamClient175 re-application overwriting the new values. Apply through the single applier ([50](50%20Per-map%20lighting%20zones%20and%20client%20overrides.md)).
- [ ] Light attached to heroes.

## Sources (what was read)
- Builds on notes [29](29%20Gotham%20art%20direction.md), [35](35%20Night%20lighting%20that%20stays%20readable.md), [39](39%20Atmosphere%20recipes.md) and [45](45%20Local%20lights%20range%20120%20and%20shadow%20cost.md), with their sources: [Lighting for darkness](https://book.leveldesignbook.com/process/lighting/darkness), [Light sources](https://create.roblox.com/docs/effects/light-sources), [Extended Light Ranges](https://devforum.roblox.com/t/extended-light-ranges-doubling-the-limit-to-120/3954367), [Atmospheric effects](https://create.roblox.com/docs/environment/atmosphere).
- Vault: [Gotham City](../../SMASH%20Maps/Gotham%20City.md) (current values), [Decisions](../../../99%20Vault%20Administration/History/Decisions.md).

## Evidence limits
- Untested starting values.
- Gotham's current street-light ranges and counts weren't read.

## Next exercise
In a scratch copy, light one Gotham pocket with this recipe and run the three-dummy test at quality 2, 5 and 10.

Related: [29 Gotham art direction](29%20Gotham%20art%20direction.md) · [35 Night lighting](35%20Night%20lighting%20that%20stays%20readable.md) · [69 Lighting preset as data](69%20Lighting%20preset%20as%20data%20and%20audit%20script.md) · [INDEX](INDEX.md)
