---
title: HDR audio and a Roblox approximation
tags: [research, audio, mix, hdr, dynamics]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# HDR audio and a Roblox approximation

**Purpose:** explain high-dynamic-range (HDR) audio mixing and how SMASH could get its main benefit without middleware.

## Mechanism
Wwise's HDR system lets designers assign sounds "real-world" loudness values spanning a far wider range than a speaker can play, then maps them into the output range at runtime. At each moment the loudest active sound is placed at the top of a fixed-width window (the output's usable range) and everything else is placed relative to it; sounds that fall below the window's bottom become inaudible. When a louder sound starts, the window slides up (quieter sounds drop); when it ends, the window slides back down gently. The HDR bus behaves like a limiter/compressor with an instant attack, an adjustable release (how fast the window returns) and a threshold (the lowest the window can sit).

The result: an explosion automatically makes footsteps and ambience recede, then they return, like a camera's auto-exposure. God of War Ragnarok used HDR only for combat and big events, tuned with pink noise so the ducking itself was inaudible, and excluded music and dialogue. Overwatch tried HDR first, then moved to a threat-based importance system ([33](33%20Threat-weighted%20mixing.md)).

## Application to Smash Universe
Roblox has no HDR bus, but two cheap approximations exist:
1. **Event-driven window:** each sound category has a "virtual loudness" value (e.g. T3 = 100, T2 = 90, T1 = 82, T0 = 78, footsteps = 60, ambience = 55). A client-side controller tracks the loudest active value in the last ~100 ms; lower categories are attenuated by (loudest - 80) dB x 0.5 when loudest exceeds 80, released over ~400 ms. Implemented by tweening category AudioFaders.
2. **Signal-driven compression:** route Combat into an `AudioCompressor` whose **Sidechain** pin is fed by the T2/T3 impact bus; Movement and Ambience pass through compressors keyed by the same signal ([35](35%20Sidechain%20ducking%20with%20AudioCompressor.md)).

Option 1 is predictable and testable; option 2 reacts to the actual audio. Start with option 1 for Movement and Ambience only, exclude Music, Voice and Threat (as God of War did).

## Failure checklist
- [ ] HDR-like ducking applied to voice or threat cues.
- [ ] Release so fast the ambience pumps after every hit.
- [ ] Window driven by M1s (constant ducking in every fight).
- [ ] Ducking audible as a "breathing" background.
- [ ] Virtual loudness values not documented (impossible to tune).

## Sources
- [Wwise Help: Understanding HDR](https://www.audiokinetic.com/en/library/2025.1.12_9287/?source=Help&id=understanding_hdr): read (window, sliding, worked example).
- [Wwise Help: Using HDR](https://www.audiokinetic.com/en/library/2025.1.12_9287/?source=Help&id=using_hdr): read (bus as limiter with release and threshold).
- [A Sound Effect: God of War Ragnarok](https://www.asoundeffect.com/god-of-war-ragnarok-game-audio/): read via fetch summary (HDR for combat only, tuned inaudible).
- [Designing Sound: loudness ranges for console and mobile](https://designingsound.org/2013/02/20/different-loudness-ranges-for-console-and-mobile-games): read via fetch summary (HDR ratio and threshold affect loudness range).

## Evidence limits
The virtual loudness numbers and formula are proposals, not Wwise defaults.

## Next exercise
Prototype option 1 in an offline arena: log the window value per frame during a 12-bot fight and listen for pumping in ambience.

Related: [Index](INDEX.md) · [35 Sidechain ducking](35%20Sidechain%20ducking%20with%20AudioCompressor.md) · [38 Loudness range across devices](38%20Loudness%20range%20across%20devices.md) · [31 Mix bus hierarchy](31%20Mix%20bus%20hierarchy%20for%20SMASH.md)
