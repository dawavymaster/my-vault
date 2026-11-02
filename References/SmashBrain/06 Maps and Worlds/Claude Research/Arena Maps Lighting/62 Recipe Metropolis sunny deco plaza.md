---
title: Recipe - Metropolis sunny deco plaza
tags: [recipe, lighting, metropolis, preset, maps, research, track-n]
date: 2026-10-25
---
# Recipe: Metropolis sunny deco plaza

## Purpose
An exact, starting-point lighting and environment preset for Metropolis ("Ocean-liner Deco Noon"), with layout notes for a focal plaza. Use it as the reference values for a future polish pass, applied only through the map's client zone preset ([50](50%20Per-map%20lighting%20zones%20and%20client%20overrides.md)).

## Mechanism (own words)
The aim is a bright, warm, optimistic afternoon:
- a warm sun key and cool sky fill;
- soft-edged shadows;
- a light atmosphere that steps the skyline back;
- PBR reflections for bronze and glass;
- very light post effects.

Every value sits inside the light-map bands of [38](38%20Lighting%20service%20properties%20with%20SMASH%20ranges.md). Brightness is spent on the world's mid-tones, so heroes and VFX keep the top of the range.

## Application to Smash Universe
**Place-wide (Studio Properties only, shared by every map):** `LightingStyle = Realistic`, `PrioritizeLightingQuality = true` (see [37](37%20Unified%20Lighting%20LightingStyle%20and%20PrioritizeLightingQuality.md)).

**Lighting (zone preset):**

| Property | Value |
|---|---|
| ClockTime | 14.8 |
| GeographicLatitude | 35 |
| Brightness | 3.0 |
| Ambient | (88, 86, 82) |
| OutdoorAmbient | (138, 146, 160) |
| ColorShift_Top | (255, 240, 215) |
| ColorShift_Bottom | (0, 0, 0) |
| EnvironmentDiffuseScale | 0.5 |
| EnvironmentSpecularScale | 0.7 |
| ExposureCompensation | 0.0 |
| ShadowSoftness | 0.2 |
| GlobalShadows | true |

**Atmosphere:**

| Property | Value |
|---|---|
| Density | 0.28 |
| Offset | 0.25 |
| Color | (205, 220, 235) |
| Decay | (255, 225, 190) |
| Glare | 0.3 |
| Haze | 1.2 |

**Sky and weather:**
- Default Roblox sky or an approved blue-cumulus skybox (moderation-checked), with the sun shown.
- `Terrain.Clouds`: Cover 0.45, Density 0.25, Color (255, 255, 255), Enabled.
- `Workspace.GlobalWind` = (6, 0, 2).

**Post-effects (one of each in Lighting):**

| Effect | Settings |
|---|---|
| BloomEffect | Intensity 0.25, Size 18, Threshold 1.6 |
| ColorCorrectionEffect | Brightness 0, Contrast 0.05, Saturation 0.05, TintColor (255, 252, 248) |
| SunRaysEffect | Intensity 0.06, Spread 0.6 |
| ColorGradingEffect | TonemapperPreset Default |
| DepthOfField | none in gameplay |

**Local lights (daytime: minimal):**
- Ad screens keep their existing LightInfluence 0 and Brightness 2.4. Optional shadowless SurfaceLight on the two biggest screens: Range 20, Brightness 0.6, colour sampled from the screen's average.
- Shop interiors visible through ground-floor glass: one shadowless PointLight each, Range 16, Brightness 1, Color (255, 236, 205).

**Focal plaza layout (roundabout pocket):**
- Plaza radius 36 (the existing road ring).
- Island radius 22 with the Superman statue as the round central cover.
- 4 low planters (3 studs) at the island rim, on the diagonals.
- Flags and banners at 10+ studs.
- Three exits along the roads, plus one alley loop per quadrant ([08](08%20Lanes%20chokepoints%20and%20circulation%20in%20FFA.md)).

**Acceptance checks:**
- Floor luma 100 to 170 and walls 110 to 190 in the 8 gameplay views.
- Dummy ΔL ≥ 30 for 2 of 3 dummies.
- No bloom halo on a white dummy in front of an ad screen.
- No sky ghosting through the skyline.
- Hero red cape hue shift under 5 degrees.

## Failure checklist
- [ ] Values applied to the global Lighting service instead of the zone preset.
- [ ] Stone blooming (Threshold too low).
- [ ] The skyline ring as crisp as near buildings (Density too low).
- [ ] Ad screen brighter than a white costume.
- [ ] Shadows too hard (ShadowSoftness 0) on blocky R6, which looks harsh.

## Sources (what was read)
- Builds on notes [38](38%20Lighting%20service%20properties%20with%20SMASH%20ranges.md), [39](39%20Atmosphere%20recipes.md), [42](42%20Bloom%20without%20blinding.md), [43](43%20ColorCorrection%20and%20ColorGrading%20for%20map%20mood.md) and [44](44%20SunRays%20and%20DepthOfField%20in%20gameplay%20and%20cinematics.md), and the Roblox docs cited there: [Global lighting](https://create.roblox.com/docs/environment/lighting), [Atmospheric effects](https://create.roblox.com/docs/environment/atmosphere), [Post-processing effects](https://create.roblox.com/docs/environment/post-processing-effects), [Dynamic clouds](https://create.roblox.com/docs/environment/clouds).
- Vault: [Metropolis](../../SMASH%20Maps/Metropolis.md) (ClockTime about 15, palette, screens), [28 Metropolis art direction](28%20Metropolis%20art%20direction.md).

## Evidence limits
- **Untested starting values.** They must be applied in a scratch copy and judged from gameplay-camera screenshots and a motion capture before any live change.
- The current live Metropolis values weren't read.

## Next exercise
Apply this preset in a scratch copy and capture the 8 views. Adjust Brightness and Exposure in 0.1 steps until the luma bands pass, then record the final values here with the date.

Related: [28 Metropolis art direction](28%20Metropolis%20art%20direction.md) · [69 Lighting preset as data](69%20Lighting%20preset%20as%20data%20and%20audit%20script.md) · [70 Map review checklist](70%20Map%20review%20checklist.md) · [INDEX](INDEX.md)
