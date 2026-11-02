---
title: Legacy Sound, SoundGroup and RollOffMode
tags: [research, audio, roblox, legacy, api]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Legacy Sound, SoundGroup and RollOffMode

**Purpose:** document the legacy audio API SMASH currently relies on (Sound135, CinemaAudio264 SoundGroups, voice scripts) so changes respect it until a deliberate migration.

## Mechanism
- **Sound:** `SoundId` (ContentId) or `AudioContent`; `Volume`, `PlaybackSpeed` (pitch; `Pitch` is deprecated), `Looped`, `PlaybackRegion`/`LoopRegion` (with `PlaybackRegionsEnabled`), `TimePosition`, `TimeLength`, `IsLoaded`, `IsPlaying`, `PlaybackLoudness` (0-1000 live level), `PlayOnRemove`, `SoundGroup`. Methods Play, Pause, Resume, Stop; events Loaded, Played, Ended, DidLoop, Paused, Resumed, Stopped. Parented to a BasePart or Attachment it is 3D; elsewhere it is 2D.
- **3D falloff:** `RollOffMode` with `RollOffMinDistance` and `RollOffMaxDistance` (EmitterSize/MinDistance/MaxDistance are deprecated):
  - *Inverse*: volume = min/distance beyond the minimum (realistic, long tail).
  - *Linear*: straight line from min to max.
  - *LinearSquare*: the linear value squared (faster early drop).
  - *InverseTapered*: the lesser of Inverse and LinearSquare: natural near, clean to zero at max.
- **SoundGroup:** a volume multiplier (and effect host) for all Sounds assigned to it.
- **SoundService:** `AmbientReverb` (ReverbType preset), `RolloffScale`, `DopplerScale`, `DistanceFactor`, `ListenerType`/`SetListener`, `PlayLocalSound` (plays a copy only for the calling client), `RespectFilteringEnabled` (whether client Sound playback replicates to the server), `GetMixerTime`, `CharacterSoundsUseNewApi`, `DefaultListenerLocation`, `AcousticSimulationEnabled`.

The docs mark Sound, SoundGroup and SoundEffect as discouraged in favour of the modular objects, and warn that clicking an audio asset in the Toolbox inserts a Sound rather than an AudioPlayer.

## Application to Smash Universe
- Keep legacy systems working; do not mix a half-migrated category (e.g. some M1 hits as Sounds, some as AudioPlayers) because the two paths have different routing and volume behaviour.
- For legacy combat Sounds, use **InverseTapered** with Min/Max chosen from the category table in [41](41%20Distance%20rolloff%20curves%20for%20arenas.md).
- `PlaybackLoudness` can drive debug meters or light reactive effects for legacy Sounds; AudioAnalyzer replaces it in the new API.
- Migration should go category by category (UI first, then music, then combat), each with a listening comparison, following the vault's migration-boundaries note.

## Failure checklist
- [ ] New code using deprecated `Pitch`, `MinDistance`, `MaxDistance` or `EmitterSize`.
- [ ] Toolbox-inserted Sounds silently added to a new-API category.
- [ ] RollOffMax left at the default for combat sounds (audible too far).
- [ ] Category half-migrated.

## Sources
- [Roblox Sound, SoundGroup, SoundService API YAML](https://github.com/Roblox/creator-docs/tree/main/content/en-us/reference/engine/classes): read via extracted summaries.
- [Roblox RollOffMode enum YAML](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/enums/RollOffMode.yaml): read.
- [Roblox audio assets guide](https://create.roblox.com/docs/audio/assets): read (Toolbox inserts a Sound warning).
- Vault: [Legacy and modular audio migration boundaries](../../Development%20Studies/Audio/Legacy%20and%20modular%20audio%20migration%20boundaries.md).

## Evidence limits
Which SMASH systems use which API was taken from vault notes (Sound135, CinemaAudio264 SoundGroups), not re-inspected.

## Next exercise
From the latest offline save, count Sound instances vs AudioPlayer instances by folder to plan the migration order.

Related: [Index](INDEX.md) · [53 Roblox modular audio graph](53%20Roblox%20modular%20audio%20graph.md) · [41 Distance rolloff curves](41%20Distance%20rolloff%20curves%20for%20arenas.md) · [31 Mix bus hierarchy](31%20Mix%20bus%20hierarchy%20for%20SMASH.md)
