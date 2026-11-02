---
title: Sidechain ducking with AudioCompressor
tags: [research, audio, roblox, compressor, ducking]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Sidechain ducking with AudioCompressor

**Purpose:** show how Roblox's AudioCompressor sidechain can duck one bus automatically from another (voice over music, big hits over ambience).

## Mechanism
A compressor lowers its input when the signal exceeds a threshold. With a **sidechain**, the compressor listens to a *different* signal to decide when to compress: music is compressed whenever the voice bus is loud. Mortal Kombat 1 used sidechain compression more than previous titles, as a light treatment so gameplay-critical sounds cut through; God of War used it to duck smaller sounds during big attacks and to keep the final boss dialogue intelligible.

Roblox's `AudioCompressor` exposes **Input** and **Sidechain** pins (targeted via `Wire.TargetName`) and an **Output** pin. Its properties and documented ranges:
- `Threshold` -60 to 0 dB (level where compression starts),
- `Ratio` 1 to 50,
- `Attack` 0.0001 to 0.5 s,
- `Release` 0.01 to 5 s,
- `MakeupGain` -30 to +30 dB,
- `Bypass`.
The docs explicitly mention ducking as a use.

## Application to Smash Universe
Voice-over-music duck:
```
Music fader --Wire(TargetName="Input")--> MusicDuck (AudioCompressor) --> Master
Voice fader --Wire--> Master
Voice fader --Wire(TargetName="Sidechain")--> MusicDuck
```
Starting values (to tune by ear): Threshold -30 dB, Ratio 4, Attack 0.02 s, Release 0.4 s, MakeupGain 0. With a voice line at typical level, this gives several dB of reduction only while speech is present.

Big-hit-over-ambience duck: Ambience -> AmbDuck (Input); T2/T3 impact bus -> AmbDuck (Sidechain); Threshold -24 dB, Ratio 3, Attack 0.005 s, Release 0.5 s.

Notes:
- One output can feed several wires, so a bus can go to both the master and a sidechain.
- Sidechain ducking reacts to signal level, so it follows real loudness; scripted fader ducks ([30](30%20Music%20ducking%20for%20big%20moments.md)) follow events. Use sidechain for "always on" relationships, scripted ducks for authored moments.
- The player's own volume remains at the faders upstream; the compressor never restores a stale value.

## Failure checklist
- [ ] Sidechain wired to the compressor's Input pin by mistake (no ducking or doubled audio).
- [ ] Release too short (pumping between words).
- [ ] Ratio so high that music disappears.
- [ ] Threat cues routed through a ducked bus.
- [ ] Settings copied without listening at real levels.

## Sources
- [Roblox AudioCompressor API YAML](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/AudioCompressor.yaml): read (pins, property ranges).
- [Roblox audio effects guide](https://create.roblox.com/docs/audio/effects): read (compressor useful for ducking).
- [A Sound Effect: Mortal Kombat 1](https://www.asoundeffect.com/mortal-kombat-1-game-audio/) and [God of War (2018)](https://asoundeffect.com/god-of-war-sound/): read via fetch summaries (sidechain use).

## Evidence limits
Starting values are proposals; how Roblox's compressor responds to its sidechain at these settings was not tested.

## Next exercise
Wire the voice-over-music duck in an offline place, play a voice line over music, and read an `AudioAnalyzer.RmsLevel` on the music output before, during and after the line to measure the actual reduction.

Related: [Index](INDEX.md) · [30 Music ducking](30%20Music%20ducking%20for%20big%20moments.md) · [54 Roblox audio effects reference](54%20Roblox%20audio%20effects%20reference%20for%20combat.md) · [58 AudioAnalyzer as a meter](58%20AudioAnalyzer%20and%20GetWaveformAsync%20as%20meters.md)
