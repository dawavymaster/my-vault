---
title: Pitch and volume randomization
tags: [research, audio, variation, repetition, roblox]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Pitch and volume randomization

**Purpose:** reduce the "machine-gun effect" of identical repeated sounds without changing what a sound means.

## Mechanism
When the exact same file plays many times in a row, the ear notices the copy and the game feels cheap. Middleware tools (Wwise, FMOD) let a designer add small random offsets to pitch and volume on every play. Because pitch and duration are linked when playback speed changes, a small speed change slightly changes length too, which further hides repetition.

The size of the offset matters:
- **Pitch:** about +/-3-6% (roughly +/-0.5-1 semitone) hides repetition on impacts and footsteps. Beyond about +/-8% the sound starts to change character: a heavy hit pitched up 10% sounds like a lighter hit, which corrupts the tier ([03 Weight tiers](03%20Weight%20tiers%20matched%20to%20hitstop.md)).
- **Volume:** about +/-1-2 dB is enough. Larger swings make some hits feel weaker for no reason.
- **Voice lines:** no pitch randomization at all; it makes actors sound wrong. Vary by alternate takes instead.
- **UI:** almost none. UI sounds should be consistent so they are learned; at most +/-2% on rapid repeated clicks.

## Application to Smash Universe
Roblox `AudioPlayer.PlaybackSpeed` (range 0-20) and legacy `Sound.PlaybackSpeed` change pitch and speed together. `AudioPitchShifter` changes pitch without speed but adds latency from its buffer window, so for short impacts prefer PlaybackSpeed.

Proposed ranges per category (multipliers on PlaybackSpeed):

| Category | Speed range | Volume range | Notes |
|---|---|---|---|
| T0 M1 impacts | 0.95-1.05 | +/-1.5 dB | plus 4-6 file variants |
| T1/T2 impacts | 0.97-1.03 | +/-1 dB | weight must stay stable |
| T3 ultimate hits | 1.0 | 0 | authored, never random |
| Whooshes | 0.92-1.08 | +/-2 dB | can vary more; no weight meaning |
| Footsteps | 0.94-1.06 | +/-2 dB | per-hero family |
| Voice lines and efforts | 1.0 | 0 | alternate takes only |
| UI | 1.0 (0.98-1.02 for repeated clicks) | 0 | consistency first |

Implementation note: convert dB to a linear multiplier with `10^(dB/20)`; +1.5 dB is about x1.19, -1.5 dB about x0.84. Apply randomization on the client that plays the sound; it does not need to replicate.

## Failure checklist
- [ ] Heavy hits randomized so far up that they sound like light hits.
- [ ] Voice lines pitch-shifted (chipmunk or slowed actor).
- [ ] UI confirm sound changes pitch so players stop recognising it.
- [ ] Randomization used as the only variation source on M1 (needs alternate files too).
- [ ] AudioPitchShifter on short hits causing late transients.

## Sources
- [Roblox AudioPlayer API (creator-docs YAML)](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/AudioPlayer.yaml): read (PlaybackSpeed controls pitch, range 0-20; Volume 0-10).
- [Roblox audio effects guide](https://create.roblox.com/docs/audio/effects): read (PitchShifter changes pitch without speed).
- [Wwise Help: Creating Random Containers](https://www.audiokinetic.com/en/library/2025.1.12_9287/?source=Help&id=creating_random_container): read (fighting-game attack/hit/reaction sounds as the example use case).
- [A Sound Effect: God of War Ragnarok](https://www.asoundeffect.com/god-of-war-ragnarok-game-audio/): read via fetch summary (a moving notch filter on player attacks broke up frequency repetition).

## Evidence limits
Percentage ranges are common practitioner values, not taken from a cited spec. The AudioPitchShifter latency point is inferred from its WindowSize property, not measured.

## Next exercise
Fire the same M1 impact 30 times at 6 hits per second with (a) no randomization, (b) speed +/-5% only, (c) 5 variants plus speed +/-5%. Record which version listeners call repetitive.

Related: [Index](INDEX.md) · [06 Shuffle selection](06%20Shuffle%20selection%20and%20anti-repeat.md) · [07 M1 string escalation](07%20M1%20string%20escalation%20without%20fatigue.md) · [Variation without changing threat meaning](../../Development%20Studies/Audio/Variation%20without%20changing%20threat%20meaning.md)
