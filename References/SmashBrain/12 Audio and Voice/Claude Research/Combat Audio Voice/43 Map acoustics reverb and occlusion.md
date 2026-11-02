---
title: Map acoustics, reverb and occlusion
tags: [research, audio, reverb, occlusion, maps, roblox]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Map acoustics, reverb and occlusion

**Purpose:** give each SMASH arena a believable acoustic space (open street, hall, cave, rooftop) and decide whether to use Roblox's acoustic simulation.

## Mechanism
Reverb tells the brain what kind of space it is in; occlusion (muffling through walls) tells it what's hidden. Overwatch muffled enemies by path length rather than straight-line walls, to create a sense of safety in hiding spots. Spider-Man changed obstruction so distant gunfire around a building was *not* muffled, so players could locate fights: realism yields to information. God of War Ragnarok had a dedicated lead for world, ambience and reverb.

Roblox tools:
- `SoundService.AcousticSimulationEnabled` plus `AcousticSimulationEnabled` on both an `AudioEmitter` and an `AudioListener` enable automatic occlusion (muffling through walls), diffraction (bending around corners) and reverberation (new API).
- `AudioReverb` effect: DecayTime, Density, Diffusion, DryLevel, WetLevel, EarlyDelayTime, LateDelayTime, HighCutFrequency, LowShelf settings, ReferenceFrequency, DecayRatio.
- Legacy: `SoundService.AmbientReverb` preset (ReverbType) for Sounds.
- `AudioEqualizer`/`AudioFilter` for manual muffling (low-pass) when inside or behind cover.

## Application to Smash Universe
| Map type | Reverb character | Suggested AudioReverb start |
|---|---|---|
| Open city (Metropolis Crossroads) | short slap from buildings, little tail | DecayTime 0.8-1.2 s, WetLevel low, EarlyDelay ~0.02 |
| Hall of Justice lobby | large hall, smooth | DecayTime 2-3 s, Diffusion high, moderate Wet |
| Cave/temple arenas | long, dark | DecayTime 2.5-4 s, HighCut 4-6 kHz |
| Rooftop/sky | nearly dry | Wet very low |

Rules:
- Put reverb on a send-like path for **ambience and others' combat**, not on own M1 transients (reverb smears fast hits) or UI.
- Voice lines get a light touch of the map reverb for placement, kept intelligible.
- Before enabling acoustic simulation, test cost on mobile and test that it never muffles a telegraph a player needs; like Spider-Man, information beats realism.

## Failure checklist
- [ ] Long reverb on M1 hits (mud at M1 cadence).
- [ ] Reverb on UI sounds.
- [ ] Acoustic simulation muffling a nearby threat around a corner.
- [ ] One reverb preset for every map.
- [ ] Lobby reverb carried into the match.

## Sources
- [Roblox AudioEmitter/AudioListener/SoundService API YAML](https://github.com/Roblox/creator-docs/tree/main/content/en-us/reference/engine/classes): read (AcousticSimulationEnabled: occlusion, diffraction, reverberation; requires both ends).
- [Roblox AudioReverb API YAML](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/AudioReverb.yaml): read (property list).
- [PCGamesN: Overwatch](https://pcgamesn.com/overwatch/overwatch-devs-on-creating-a-game-you-can-play-by-sound-and-announcing-dolby-atmos-support) and [A Sound Effect: Spider-Man](https://www.asoundeffect.com/marvels-spider-man-sound/): read via fetch summaries.
- Vault: [Environmental transitions without mix jumps](../../Development%20Studies/Audio/Environmental%20transitions%20without%20mix%20jumps.md).

## Evidence limits
Reverb values are starting points; acoustic simulation performance on Roblox mobile was not measured.

## Next exercise
On one arena, enable acoustic simulation for others' combat only and play a 4-bot fight on a phone, logging frame time and checking whether any telegraph became hard to locate.

Related: [Index](INDEX.md) · [41 Distance rolloff curves](41%20Distance%20rolloff%20curves%20for%20arenas.md) · [54 Roblox audio effects reference](54%20Roblox%20audio%20effects%20reference%20for%20combat.md) · [Maps](../../../06%20Maps%20and%20Worlds/SMASH%20Maps/INDEX.md)
