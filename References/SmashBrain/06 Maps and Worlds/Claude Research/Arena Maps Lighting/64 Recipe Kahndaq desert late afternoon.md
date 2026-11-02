---
title: Recipe - Kahndaq desert late afternoon
tags: [recipe, lighting, kahndaq, desert, preset, maps, research, track-n]
date: 2026-10-25
---
# Recipe: Kahndaq desert late afternoon

## Purpose
An exact starting preset for Kahndaq ("Dust and Stone Dusk"). It keeps the owner's late-afternoon sun (ClockTime 16.4, sun in the west, Sphinx facing west) and the gritty, muted palette, while controlling glare and dust so fighters stay readable.

## Mechanism (own words)
- Warm, low sun key with an amber top shift and a faint violet shadow side.
- Warm ambient so shadows are brown, not black.
- Dust haze with moderate glare and a red-orange decay away from the sun.
- Rays kept low, because the sun is in view.
- Brazier fire as the only warm emissive accent.

All values sit inside the mid-key bands of [38](38%20Lighting%20service%20properties%20with%20SMASH%20ranges.md).

## Application to Smash Universe
**Lighting (zone preset):**

| Property | Value |
|---|---|
| ClockTime | 16.4 (current) |
| GeographicLatitude | 25 |
| Brightness | 2.4 |
| Ambient | (92, 80, 66) |
| OutdoorAmbient | (140, 124, 104) |
| ColorShift_Top | (255, 205, 150) |
| ColorShift_Bottom | (40, 30, 50) |
| EnvironmentDiffuseScale | 0.45 |
| EnvironmentSpecularScale | 0.4 |
| ExposureCompensation | 0.05 |
| ShadowSoftness | 0.25 |
| GlobalShadows | true |

The existing map attributes AmbientTint (0.58, 0.51, 0.42) and FogTint (0.86, 0.72, 0.54) are colour *ratios*. The values above keep the same warm ratio: 92/80/66 is about 0.58/0.50/0.42 of 158. Compare them with how the current script interprets the attributes before replacing anything.

**Atmosphere:**

| Property | Value |
|---|---|
| Density | 0.36 |
| Offset | 0.20 |
| Color | (230, 200, 160) |
| Decay | (190, 120, 80) |
| Glare | 0.6 (max 0.8) |
| Haze | 1.8 |

**Sky and weather:**
- Warm dusk sky, sun shown, SunAngularSize 22.
- `Terrain.Clouds`: Cover 0.1, Density 0.15, Color (255, 240, 225).
- GlobalWind (12, 0, 0), blowing away from the western sun side (check the axis against the Sphinx at +X 460). An optional gust cycle drives a sand-gust telegraph ([41](41%20Dynamic%20clouds%20and%20global%20wind.md)).

**Post-effects:**

| Effect | Settings |
|---|---|
| BloomEffect | Intensity 0.3, Size 20, Threshold 1.4 |
| ColorCorrectionEffect | Brightness 0, Contrast 0.05, Saturation -0.08, TintColor (255, 248, 238) |
| SunRaysEffect | Intensity 0.08, Spread 0.5 |
| DoF | none in gameplay |

**Local lights:**

| Light | Settings |
|---|---|
| Brazier fire | PointLight on an Attachment above the flame: Range 20, Brightness 1.5, Color (255, 150, 70), Shadows false. Flicker ±15 % at about 6 to 10 Hz (the existing KahndaqFire195 handles flicker) |
| Temple interior (hypostyle) | SpotLights from roof slits, Face Bottom, Angle 45, Range 60, Brightness 2, Color (255, 220, 170). 2 with Shadows true for dramatic shafts |
| Souk shade | none. Shade cloth creates shadow; keep it opaque ([55](55%20Transparency%20overdraw%20and%20foliage.md)) |

**Materials:**
- `SandstoneKahndaqPaving` MaterialVariant, Organic pattern, StudsPerTile 20.
- Sand terrain drifts at the edges.
- Gold only on a few accent props ([32](32%20Kahndaq%20desert%20art%20direction.md)).

**Acceptance checks:**
- Walls luma 110 to 170 and ground 90 to 140.
- Shadows not below 45.
- The west-facing views (looking at the sun) still show dummies with ΔL ≥ 20.
- Accent pixels (saturation over 45 %) under 5 % in the fight band.
- No skybox ghosting through the dunes.

## Failure checklist
- [ ] Glare above 0.8, blinding west views.
- [ ] Shadows going black-brown below 40.
- [ ] Gold or saturated colour creeping back.
- [ ] Brazier lights casting shadows (flicker shadows are costly and noisy).
- [ ] Haze erasing the Sphinx from spawns.

## Sources (what was read)
- Builds on notes [32](32%20Kahndaq%20desert%20art%20direction.md), [39](39%20Atmosphere%20recipes.md), [44](44%20SunRays%20and%20DepthOfField%20in%20gameplay%20and%20cinematics.md) and [45](45%20Local%20lights%20range%20120%20and%20shadow%20cost.md), with their Roblox doc sources ([Atmospheric effects](https://create.roblox.com/docs/environment/atmosphere), [Post-processing effects](https://create.roblox.com/docs/environment/post-processing-effects), [Light sources](https://create.roblox.com/docs/effects/light-sources)).
- Vault: [Egyptian Village](../../SMASH%20Maps/Egyptian%20Village.md) (ClockTime 16.4, tints, Sphinx west), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits
- Untested starting values.
- How the current script uses the AmbientTint and FogTint attributes wasn't read.

## Next exercise
Read the Kahndaq lighting applier (read-only) to learn how the tint attributes map onto Lighting, then reconcile this recipe with it.

Related: [32 Kahndaq desert art direction](32%20Kahndaq%20desert%20art%20direction.md) · [69 Lighting preset as data](69%20Lighting%20preset%20as%20data%20and%20audit%20script.md) · [14 Symmetry and balance](14%20Symmetry%20and%20balance%20for%20FFA%20and%202v2.md) · [INDEX](INDEX.md)
