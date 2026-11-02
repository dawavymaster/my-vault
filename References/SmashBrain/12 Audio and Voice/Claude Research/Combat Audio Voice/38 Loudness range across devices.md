---
title: Loudness range across devices
tags: [research, audio, loudness, lra, mobile, dynamics]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Loudness range across devices

**Purpose:** decide how much loud-to-quiet contrast SMASH can afford, given players on phones in noisy rooms and on headphones in quiet ones.

## Mechanism
**Loudness range (LRA)** is a statistical measure of how much loudness varies across a segment, ignoring silence and the most extreme quiet and loud moments (so one huge explosion barely moves it). Designing Sound's 2013 article frames it by context: about 5-10 LU is low, 15-20 LU is high, and EBU R128 suggests more than 20 LU is probably excessive. A mobile puzzle game in a noisy commute wants low LRA; a family game on TV speakers medium; a console war game in a quiet room high. Sony's Garry Taylor made the same point: keep average loudness fixed and change the *range* for the target system. The IESD mobile recommendation is an LRA of 10-15 LU.

Ways to reduce excessive range: fix individual outliers first, then gentle upward compression on the mix (low threshold, ratio about 1:1.2-1:1.5, release over 1 s), and sidechain ducking so key sounds lower the ambience. Offering players a dynamic range option ("night mode" or "small speakers") is a professional solution.

## Application to Smash Universe
- Target LRA about **10-14 LU** for gameplay.
- Offer a **"Small speakers / Night mode"** setting later: it enables a compressor on the master (`AudioCompressor` Threshold about -30 dB, Ratio 2-3, Release 1 s, MakeupGain +4 dB) so quiet voice and footsteps survive on phones. Default off on PC, possibly on for touch devices (decide by testing).
- Cutscenes may run a little wider (12-16 LU) because players watch rather than act, but never louder on average than gameplay.
- The 21 LU spread in voice files ([37](37%20Measured%20loudness%20of%20SMASH%20voice%20files.md)) alone would exceed a sensible LRA, so asset consistency comes before any mix compression.

## Failure checklist
- [ ] Wide-range mix that only works on headphones.
- [ ] Master compression used to hide inconsistent assets.
- [ ] Night mode that also boosts harsh highs (fatigue).
- [ ] Cutscene average louder than gameplay.
- [ ] LRA never measured, only guessed.

## Sources
- [Designing Sound: Different loudness ranges for console and mobile games](https://designingsound.org/2013/02/20/different-loudness-ranges-for-console-and-mobile-games): read via fetch summary (LRA ranges, scenarios, compression and ducking advice, dynamic-range option).
- [Designing Sound: Garry Taylor interview](https://designingsound.org/2012/07/30/video-games-and-loudness-standards-interview-with-sonys-garry-taylor/): read via fetch summary (adjust range, not average).
- [IESD v03.02](https://www.audiogang.org/wp-content/uploads/2015/04/IESD-Mix-Ref-Levels-v03.02.pdf): read (mobile LRA 10-15 LU).

## Evidence limits
SMASH's actual LRA is unmeasured. Compressor settings are starting proposals.

## Next exercise
Measure LRA of a recorded 30-minute session (PyAV `ebur128` also reports LRA in its metadata as `lavfi.r128.LRA`); then measure again with a test master compressor and compare on a phone.

Related: [Index](INDEX.md) · [36 Loudness targets](36%20Loudness%20targets%20for%20a%20Roblox%20fighter.md) · [40 Phone speaker and mono checks](40%20Phone%20speaker%20and%20mono%20checks.md) · [34 HDR audio](34%20HDR%20audio%20and%20a%20Roblox%20approximation.md)
