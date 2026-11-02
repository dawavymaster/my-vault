---
title: Distance rolloff curves for arenas
tags: [research, audio, spatial, rolloff, roblox]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Distance rolloff curves for arenas

**Purpose:** choose how fast each category of SMASH sound fades with distance, using Roblox's AudioEmitter curves (new API) or RollOffMode (legacy Sound).

## Mechanism
Real sound falls off with an inverse law (each doubling of distance about -6 dB), which never quite reaches silence; games usually want sounds to end at a chosen distance. God of War gave small enemies a short audible radius and large creatures multiple emitters; Overwatch measured path length so sounds behind walls were muffled.

Roblox options:
- **New API:** `AudioEmitter.DistanceAttenuationMode` presets `Inverse`, `InverseTapered`, `Linear`, `LinearSquared` use `DistanceAttenuationBounds` (min,max; default 4 to 10,000 studs). `Custom` (the default mode) uses a curve set with `SetDistanceAttenuation({ [distance] = volume, ... })` with up to 400 points, linearly interpolated; Studio has an attenuation curve editor (`SoundService:OpenAttenuationCurveEditor`). Listeners can also have their own distance curve, and both have **angle attenuation** curves.
- **Legacy Sound:** `RollOffMode` (Inverse, Linear, LinearSquare, InverseTapered) between `RollOffMinDistance` and `RollOffMaxDistance`; `InverseTapered` takes the lesser of Inverse and LinearSquare, natural near and clean to zero far.

## Application to Smash Universe
Arenas in SMASH are roughly 150-400 studs across (check per map). Proposed custom curves (distance in studs -> volume):

| Category | Curve points | Why |
|---|---|---|
| Others' M1 impacts | 0:1, 10:1, 40:0.45, 80:0.12, 120:0 | local information only |
| Others' X/C/V hits | 0:1, 15:1, 60:0.5, 140:0.1, 200:0 | bigger events carry further |
| Telegraphs / threat | 0:1, 20:1, 80:0.6, 160:0.2, 220:0 | warnings reach further |
| G activation sting | 0:1, 40:1, 200:0.4, 400:0.1 | match-wide awareness |
| Footsteps | 0:1, 6:1, 30:0.35, 55:0 | identification near you only |
| Voice lines (others) | 0:1, 15:1, 50:0.4, 90:0 | "audible nearby, no jumble" |
| Projectile travel | 0:1, 8:1, 35:0.3, 60:0 | avoid clutter |

Use `GetAudibilityFor(listener)` to skip starting sounds that would be under ~0.05 ([32](32%20Voice%20limits%20priority%20and%20stealing.md)). If legacy Sounds remain, `InverseTapered` with Min/Max set to the 1.0 and 0 points above is the closest match.

## Failure checklist
- [ ] Default bounds (4 to 10,000) left on combat sounds: everything audible map-wide.
- [ ] Footsteps carrying as far as G stings.
- [ ] Voice lines from across the map (the owner's "no jumble" rule).
- [ ] Curves set but `DistanceAttenuationMode` not Custom (custom curve ignored).
- [ ] Legacy and new emitters using different scales for the same category.

## Sources
- [Roblox AudioEmitter API YAML](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/AudioEmitter.yaml): read (modes, bounds default 4-10,000, custom curve up to 400 points, GetAudibilityFor).
- [Roblox DistanceAttenuationMode and RollOffMode enums](https://github.com/Roblox/creator-docs/tree/main/content/en-us/reference/engine/enums): read.
- [Roblox audio objects guide](https://create.roblox.com/docs/audio/objects): read (example curve halving at 50 studs, silent at 70).
- [A Sound Effect: God of War (2018)](https://asoundeffect.com/god-of-war-sound/): read via fetch summary.

## Evidence limits
Curve values are proposals; arena sizes per map were not measured.

## Next exercise
Measure the longest sightline of each arena in studs (Track N may have it) and scale the table so the threat curve reaches about half the arena.

Related: [Index](INDEX.md) · [42 Self versus others](42%20Self%20versus%20others%20perspective.md) · [43 Map acoustics](43%20Map%20acoustics%20reverb%20and%20occlusion.md) · [Spatial warnings and listener perspective](../../Development%20Studies/Audio/Spatial%20warnings%20and%20listener%20perspective.md)
