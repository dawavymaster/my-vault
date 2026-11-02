---
title: Lighting service properties with SMASH ranges
tags: [roblox, lighting, reference, properties, research, track-n]
date: 2026-10-25
---
# Lighting service properties with SMASH ranges

## Purpose
A one-page reference for every `Lighting` property: what it does, which ones scripts can set, and the value range that suits each SMASH map key. It backs the recipes in notes 62 to 68.

## Mechanism (own words)
Roblox's docs group the Lighting properties into colour, intensity, shadows, appearance and environment.

| Property | What it does (own words) | Scriptable | Notes from the docs |
|---|---|---|---|
| `Ambient` | colour of light in areas the sky can't see (indoors, under cover) | yes | affects both indoor and outdoor areas |
| `OutdoorAmbient` | colour of light in sky-exposed areas | yes | the API doc quotes 127,127,127 as its default |
| `ColorShift_Top` | tint on surfaces facing the sun or moon | yes | |
| `ColorShift_Bottom` | tint on surfaces facing away | yes | |
| `Brightness` | strength of sun or moon light | yes | |
| `ExposureCompensation` | exposure bias before tonemapping | yes | range -5 to 5; +1 doubles, -1 halves |
| `GlobalShadows` | turns on voxel/sky shadowing and the indoor/outdoor ambient split | yes | when off, only Ambient applies |
| `ShadowSoftness` | blur of shadow edges, 0 hard to 1 soft | yes | doc default 0.2; Realistic only |
| `LightingStyle` | Realistic or Soft | **no** (Studio only) | see [37](37%20Unified%20Lighting%20LightingStyle%20and%20PrioritizeLightingQuality.md) |
| `PrioritizeLightingQuality` | keep lighting vs keep distance when scaling down | **no** | |
| `ClockTime` / `TimeOfDay` | sun position (0 to 24) | yes | linked to each other; doesn't advance unless scripted |
| `GeographicLatitude` | tilts the sun's path | yes | doesn't change ClockTime |
| `EnvironmentDiffuseScale` | ambient light taken from the sky/environment | yes | doc default 0; lower Ambient when raising it |
| `EnvironmentSpecularScale` | environment reflections on smooth or metal surfaces | yes | doc default 0; important for metal |
| `FogStart/FogEnd/FogColor` | legacy distance fog | yes | hidden when an Atmosphere exists |
| `Technology` | old lighting system selector | no | deprecated |

## Application to Smash Universe
**SMASH value ranges by map key (proposal; exact recipes in notes 62 to 68):**

| Property | Light map (Metropolis) | Mid / dusk (Kahndaq) | Dark (Gotham) | Orbital (Watchtower) |
|---|---|---|---|---|
| ClockTime | 13.5 to 15.5 | 16 to 17 | 0 to 1 (moon) | any, with a fixed sun angle |
| Brightness | 2.5 to 3.5 | 2 to 2.8 | 0.6 to 1.0 | 2.5 to 3.5 |
| Ambient (RGB) | 70 to 100 neutral-warm | 60 to 85 warm | 18 to 32 blue | 30 to 45 cool |
| OutdoorAmbient (RGB) | 120 to 150 sky-blue-grey | 110 to 140 warm | 25 to 40 blue | 40 to 60 cool |
| ColorShift_Top | pale warm (255, 240, 215) | amber (255, 205, 150) | pale cyan moon (170, 200, 230) | white (245, 245, 255) |
| ColorShift_Bottom | (0,0,0) to faint blue | faint violet | (0,0,0) | faint Earth blue (20, 40, 70) |
| EnvironmentDiffuseScale | 0.4 to 0.7 | 0.4 to 0.6 | 0.2 to 0.35 | 0.2 to 0.4 |
| EnvironmentSpecularScale | 0.5 to 0.8 | 0.4 to 0.6 | 0.4 to 0.6 (wet) | 0.7 to 1.0 (metal) |
| ExposureCompensation | -0.2 to 0.2 | -0.1 to 0.2 | -0.3 to 0.3 | -0.3 to 0.1 |
| ShadowSoftness | 0.15 to 0.25 | 0.2 to 0.3 | 0.3 to 0.5 | 0.05 to 0.15 (hard space light) |
| GlobalShadows | true | true | true | true |

**Rules:**
- Change one property at a time and screenshot after each change.
- Gotham's live preset (Ambient 20,23,27; Exposure -0.2; Brightness 0.85) sits inside the dark band.
- Per-map values must be applied by the existing client override scripts ([50](50%20Per-map%20lighting%20zones%20and%20client%20overrides.md)), not by editing the global Lighting service, which the lobby also uses.

## Failure checklist
- [ ] Fog properties edited while an Atmosphere exists (they're hidden and do nothing).
- [ ] EnvironmentDiffuseScale raised without lowering Ambient (the scene washes out).
- [ ] Exposure used as the main brightness control.
- [ ] Global Lighting edited directly, breaking the lobby or other maps.
- [ ] ClockTime animated mid-round, changing the readability the map was tuned for.

## Sources (what was read)
- Roblox, [Global lighting](https://create.roblox.com/docs/environment/lighting): read in full.
- Roblox, [Lighting API reference](https://create.roblox.com/docs/reference/engine/classes/Lighting): read the descriptions for Brightness, Exposure, GlobalShadows, ShadowSoftness, the Environment scales, Fog, LightingStyle and Technology.
- Roblox, [Customize global lighting tutorial](https://create.roblox.com/docs/tutorials/curriculums/core/building/customize-global-lighting): an example preset (Ambient 16,16,16; ColorShift_Top 196,222,255; OutdoorAmbient 134,158,190; ShadowSoftness 0; ClockTime 9; latitude 78).
- Vault: [Gotham City](../../SMASH%20Maps/Gotham%20City.md), [Egyptian Village](../../SMASH%20Maps/Egyptian%20Village.md), [Watchtower](../../SMASH%20Maps/Watchtower.md).

## Evidence limits
- The ranges are untested proposals.
- Defaults are quoted only where the docs state them; other defaults weren't verified.

## Next exercise
Dump the current Lighting values per map override ([69](69%20Lighting%20preset%20as%20data%20and%20audit%20script.md)) and place them in this table to see where each map sits.

Related: [37 Unified Lighting](37%20Unified%20Lighting%20LightingStyle%20and%20PrioritizeLightingQuality.md) · [46 Environment diffuse and specular scale](46%20Environment%20diffuse%20and%20specular%20scale.md) · [69 Lighting preset as data](69%20Lighting%20preset%20as%20data%20and%20audit%20script.md) · [INDEX](INDEX.md)
