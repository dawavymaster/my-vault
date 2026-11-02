---
title: Roblox modular audio graph
tags: [research, audio, roblox, api, audioplayer]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Roblox modular audio graph

**Purpose:** a precise reference to Roblox's new ("modular") audio objects and how they connect, for any SMASH audio implementation.

## Mechanism
The new API models real audio hardware. Objects **produce**, **consume**, **modify** or **carry** audio streams:
- `AudioPlayer` (produce): loads `Asset` (ContentId; `AssetId` string is deprecated) or `AudioContent`; properties `AutoLoad`, `AutoPlay`, `Looping`, `LoopRegion`, `PlaybackRegion` (NumberRange seconds), `PlaybackSpeed` (0-20, changes pitch), `Volume` (0-10), read-only `IsPlaying`, `IsReady`, `TimeLength`, `TimePosition`. Methods `Play(atTime?)`, `Stop(atTime?)`, `Cancel(actionId)`, `GetWaveformAsync(range, samples)`. Events `Ended`, `Looped`. Play/Stop replicate from server to client.
- `AudioEmitter` (consume into 3D): position from its parent or `PositionInstance`; distance and angle attenuation curves; `AudioInteractionGroup`; `AcousticSimulationEnabled`; `GetAudibilityFor(listener)`.
- `AudioListener` (produce from 3D): the virtual microphone; own curves and interaction group.
- `AudioDeviceOutput` (consume to speakers): optional `Player` property to target one player.
- `AudioDeviceInput` (microphone), `AudioTextToSpeech`, `AudioSpeechToText`.
- Effects (modify): Fader, Compressor, Limiter, Equalizer, Filter, Reverb, Chorus, Distortion, Echo, Flanger, PitchShifter, Tremolo, Gate, Analyzer, ChannelSplitter/Mixer.
- `Wire` (carry): `SourceInstance` + optional `SourceName` (output pin), `TargetInstance` + optional `TargetName` (input pin, e.g. a compressor's "Sidechain"); read-only `Connected`.

Two standard topologies:
- **2D:** AudioPlayer -> Wire -> AudioDeviceOutput.
- **3D:** AudioPlayer -> Wire -> AudioEmitter (on a part/attachment) ... AudioListener -> Wire -> AudioDeviceOutput. `SoundService.DefaultListenerLocation = Character` or `Camera` auto-creates the listener and an output at runtime.

The docs state Sound, SoundGroup and SoundEffect are now discouraged in favour of these objects.

## Application to Smash Universe
A reusable **3D combat voice rig** (pooled):
```
Attachment (on attacker's HumanoidRootPart or hand)
  AudioEmitter (Custom distance curve per category)
  AudioPlayer  --Wire--> CategoryFader (per attacker: threat weighting)
  CategoryFader --Wire--> AudioEmitter
```
A **2D self rig**: AudioPlayer -> SelfCombat fader -> Combat bus -> Master -> AudioDeviceOutput. Buses as in [31](31%20Mix%20bus%20hierarchy%20for%20SMASH.md).

Practical rules:
- Create rigs once, reuse by changing `Asset` and calling `Play`; check `IsReady` or preload ([56](56%20Scheduling%20preload%20and%20readiness.md)).
- One AudioPlayer can feed many wires (e.g. both a bus and an analyzer).
- Combat sounds are triggered on clients from confirmed events; server-side Play replicates, which is useful for authored world sounds but not for per-client variant choice.

## Failure checklist
- [ ] Using deprecated `AssetId` in new code instead of `Asset`.
- [ ] Emitter with no wire from a player (silent) or listener with no wire to an output (silent).
- [ ] Creating rigs per hit (garbage, load hitches).
- [ ] Mixing Sound and AudioPlayer for the same category without a plan.

## Sources
- [Roblox audio objects guide](https://create.roblox.com/docs/audio/objects): read in full.
- [Roblox audio overview](https://create.roblox.com/docs/audio): read.
- [Roblox API YAML: AudioPlayer, AudioEmitter, AudioListener, Wire, AudioDeviceOutput](https://github.com/Roblox/creator-docs/tree/main/content/en-us/reference/engine/classes): read via extracted property/method summaries.

## Evidence limits
API facts are from the documentation repository as of 2026-10-25; behaviour was not tested in Studio.

## Next exercise
Build the 3D rig in an offline place with one bot; verify the sound pans with the bot and stops cleanly when the bot is destroyed.

Related: [Index](INDEX.md) · [54 Roblox audio effects reference](54%20Roblox%20audio%20effects%20reference%20for%20combat.md) · [55 Legacy Sound](55%20Legacy%20Sound%20SoundGroup%20and%20RollOffMode.md) · [Legacy and modular audio migration boundaries](../../Development%20Studies/Audio/Legacy%20and%20modular%20audio%20migration%20boundaries.md)
