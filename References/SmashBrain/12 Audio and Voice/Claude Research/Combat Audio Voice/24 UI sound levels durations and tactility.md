---
title: UI sound levels, durations and tactility
tags: [research, audio, ui, loudness, mobile]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# UI sound levels, durations and tactility

**Purpose:** give exact production numbers for SMASH interface sounds so they stay pleasant after thousands of clicks, including on phone speakers.

## Mechanism
UI sounds repeat more than any other sound category, so small excesses add up to fatigue. A practitioner guide gives these working numbers:
- Taps and clicks roughly 30-150 ms; most cues under ~300 ms; notifications up to ~500 ms.
- Very fast attack, short decay, minimal sustain so rapid taps do not overlap.
- High-pass around 120 Hz (phones can't play lower; it only muddies), tame harsh peaks around 2-5 kHz, keep a tiny reverb at most.
- Match **perceived loudness** across the family (not just peaks); one louder cue makes the whole interface feel unbalanced.
- Add a small recorded tactile texture (finger tap, mechanical click) under a synthetic tone for physicality.
- Export uncompressed 44.1/48 kHz, mono unless stereo clearly helps, trimmed to the first transient.
- Audition on the cheapest speakers available.
- Pair every cue with a visual; let players lower UI sound separately.

## Application to Smash Universe
Production spec for SMASH UI files:

| Spec | Value |
|---|---|
| Format before upload | WAV or FLAC, 48 kHz, mono |
| Leading silence | 0 ms (trim to transient) |
| Duration | tick 40-80 ms; confirm 120-250 ms; reward up to 1.5 s (exception) |
| High-pass | 120-150 Hz |
| Loudness | family matched within +/-1 LU; set UI group so a confirm sits about 6-10 dB below a T0 hit in a match |
| Peak | sample peak no higher than -3 dBFS before upload |
| Randomization | none (except repeated rapid clicks +/-2%) |

Roblox notes: Studio transcodes imported audio; WAV/FLAC sources avoid double lossy encoding. The import guide caps files at 20 MB, 7 minutes and 48 kHz ([59](59%20Audio%20upload%20formats%20limits%20and%20quotas.md)). A UI sound in a ScreenGui can use an AudioPlayer wired straight to an AudioDeviceOutput (2D); the official 2D-audio tutorial demonstrates a button press playing an AudioPlayer and animating on its `IsPlaying` change.

## Failure checklist
- [ ] A UI cue louder than combat hits.
- [ ] Sub-bass in UI sounds.
- [ ] 2-5 kHz harshness on the error sound.
- [ ] Leading silence making buttons feel laggy.
- [ ] No separate UI volume control.

## Sources
- [Violet Recording: How to design UI sounds](https://violetrecording.com/how-to-design-ui-sounds/): read via fetch (all numbers above).
- [Roblox tutorial: Add 2D audio](https://github.com/Roblox/creator-docs/blob/main/content/en-us/tutorials/use-case-tutorials/audio/add-2D-audio.md): read (UI button example, volume choices, mix advice).
- [Roblox audio assets guide](https://create.roblox.com/docs/audio/assets): read (formats and limits, transcoding).

## Evidence limits
Numbers are a single practitioner source plus conventions; the -6 to -10 dB relation to hits is a proposal.

## Next exercise
Measure the current SMASH UI sounds (if source files exist locally) with the PyAV loudness tool in [37](37%20Measured%20loudness%20of%20SMASH%20voice%20files.md) and list any outside +/-1 LU of the family median.

Related: [Index](INDEX.md) · [23 UI sound family](23%20UI%20sound%20family%20and%20pitch%20grammar.md) · [40 Phone speaker and mono checks](40%20Phone%20speaker%20and%20mono%20checks.md) · [Player volume settings and safe defaults](../../Development%20Studies/Audio/Player%20volume%20settings%20and%20safe%20defaults.md)
