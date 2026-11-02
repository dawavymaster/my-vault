---
title: Loudness targets for a Roblox fighter
tags: [research, audio, loudness, lufs, mastering]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Loudness targets for a Roblox fighter

**Purpose:** choose measurable loudness targets (LUFS, true peak, loudness range) for SMASH assets and for the whole mix, so "too loud" becomes a number.

## Mechanism
**LUFS** (loudness units relative to full scale) measures perceived loudness using the ITU-R BS.1770 method: frequency weighting that resembles human hearing, then gated averaging that ignores silence. **Integrated loudness** is the average over a whole programme; **true peak (dBTP)** is the highest inter-sample peak; **loudness range (LRA, in LU)** describes how much loudness varies.

Industry recommendations:
- Sony's Audio Standards Working Group (Garry Taylor, 2012) recommended -23 LUFS for PS3 titles and -18 LUFS for PS Vita, +/-2 LU, measured over at least 30 minutes of representative play.
- The Game Audio Network Guild's IESD (2015, v03.02) recommends **-24 LUFS +/-2 LU** for console titles with **true peak at or below -1 dBTP**, and **-16 LUFS +/-2 LU** for mobile and handheld titles with an LRA between 10 and 15 LU. Measurement by BS.1770-3 (BS.1770-2 acceptable).
- Meta recommends -16 LUFS for Quest apps (search-result summary).
The reason mobile is louder: phones are played on small speakers in noisy places, so quiet content gets lost.

## Application to Smash Universe
Roblox players are spread across phones, tablets, PCs and consoles, and Roblox publishes no loudness spec that this session found. Proposal: **mix SMASH gameplay to about -18 LUFS integrated (+/-2 LU), true peak no higher than -1 dBTP, LRA about 10-14 LU**, a middle ground between the mobile and console recommendations. Then per-asset targets so pieces fit together before mixing:

| Asset type | Target (per file) | Peak |
|---|---|---|
| Voice lines | -20 LUFS integrated +/-1 | <= -2 dBTP |
| Effort vocals | -22 LUFS short-term max | <= -2 dBTP |
| M1 impacts (T0) | normalise by peak/short-term: about -14 to -12 LUFS short-term max | <= -1 dBTP |
| Music loops | -20 to -18 LUFS integrated | <= -1 dBTP |
| Ambience beds | -28 to -24 LUFS integrated | <= -6 dBTP |
| UI | matched family, about -20 LUFS short-term max | <= -3 dBTP |

Integrated LUFS is unreliable for files under ~1 s, so short impacts are matched by short-term maximum and by ear inside their family. In-game Volume properties then set the *mix* relationship; source files only need to be consistent.

Measurement in SMASH's environment: no ffmpeg is installed, but Python with PyAV is, and PyAV's built-in `ebur128` filter measures integrated loudness and peaks ([37](37%20Measured%20loudness%20of%20SMASH%20voice%20files.md)). In-game, `AudioAnalyzer.RmsLevel/PeakLevel` give live readings but are not LUFS ([58](58%20AudioAnalyzer%20and%20GetWaveformAsync%20as%20meters.md)).

## Failure checklist
- [ ] "Loud" judged by ear on one device only.
- [ ] Short impacts normalised by integrated LUFS (meaningless at under 1 s).
- [ ] Files normalised to 0 dBFS peak (no headroom; clipping when layered).
- [ ] Master limiter doing constant heavy limiting (flat, tiring mix).
- [ ] Cutscene and gameplay mixed to different loudness (jumps at handback).

## Sources
- [IESD Mix Recommendations v03.02 (GANG, 2015, PDF)](https://www.audiogang.org/wp-content/uploads/2015/04/IESD-Mix-Ref-Levels-v03.02.pdf): read in full (both pages).
- [Designing Sound: interview with Sony's Garry Taylor](https://designingsound.org/2012/07/30/video-games-and-loudness-standards-interview-with-sonys-garry-taylor/): read via fetch summary.
- [Meta: audio loudness meter overview](https://developers.meta.com/vr/documentation/unreal/audio-loudness-meter-overview/): search-result summary only.

## Evidence limits
The -18 LUFS SMASH target is a reasoned proposal, not a Roblox requirement. Recommendations date from 2012-2015.

## Next exercise
Capture 30 minutes of SMASH gameplay audio from a PC (system audio recording) and measure integrated loudness and LRA with the PyAV tool. Compare against the proposal before changing any asset.

Related: [Index](INDEX.md) · [37 Measured loudness of SMASH voice files](37%20Measured%20loudness%20of%20SMASH%20voice%20files.md) · [38 Loudness range across devices](38%20Loudness%20range%20across%20devices.md) · [Player volume settings and safe defaults](../../Development%20Studies/Audio/Player%20volume%20settings%20and%20safe%20defaults.md)
