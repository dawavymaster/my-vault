---
title: AudioAnalyzer and GetWaveformAsync as meters
tags: [research, audio, roblox, measurement, qa]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# AudioAnalyzer and GetWaveformAsync as meters

**Purpose:** use Roblox's own measurement tools to check levels in Studio, so mix claims are backed by numbers instead of impressions.

## Mechanism
- `AudioAnalyzer` takes one or more wired streams and reports `PeakLevel` (loudest value in the last buffer) and `RmsLevel` (average power over the last buffer); with `SpectrumEnabled`, `GetSpectrum()` returns the frequency spectrum of the last buffer at a resolution set by `WindowSize`.
- `AudioPlayer:GetWaveformAsync(timeRange, samples)` returns a sampled volume envelope of the loaded asset **without playing it**, which is useful for offline checks such as leading silence or tail length.
- Legacy `Sound.PlaybackLoudness` (0-1000) is a live level for Sounds.
None of these is LUFS: RMS is unweighted and short-window. They answer "how loud is this bus right now" and "does this asset start late", not broadcast loudness.

## Application to Smash Universe
A Studio-only **mix meter** (development tool, never shipped live):
- Wire each bus (Voice, Combat, Music, Ambience, UI, Master) into its own AudioAnalyzer.
- Every 0.1 s, convert RmsLevel and PeakLevel to dB (`20*log10(x)`) and draw small bars in a debug ScreenGui; log peaks above -1 dBFS and how often the master limiter would engage.
- Asset QA script: for each combat asset ID, `GetWaveformAsync` the first 100 ms with ~100 samples; flag assets whose first sample above -40 dB arrives later than ~5 ms (late transient) and assets whose tail exceeds the tier's maximum length.
For real LUFS, measure source files offline with the PyAV tool ([37](37%20Measured%20loudness%20of%20SMASH%20voice%20files.md)) or a PC recording of gameplay.

## Failure checklist
- [ ] Treating RmsLevel as LUFS.
- [ ] Meter left enabled in live builds.
- [ ] Analyzer wired in series (it should be a branch; one output can feed several wires).
- [ ] Judging the mix from meters alone without listening.

## Sources
- [Roblox AudioAnalyzer API YAML](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/AudioAnalyzer.yaml): read (PeakLevel, RmsLevel, GetSpectrum).
- [Roblox AudioPlayer API YAML](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/AudioPlayer.yaml): read (GetWaveformAsync analyses without playback).
- [Roblox audio effects guide](https://create.roblox.com/docs/audio/effects): read (Analyzer purpose).

## Evidence limits
Units of PeakLevel/RmsLevel (linear amplitude assumed) were not confirmed by test.

## Next exercise
Wire an analyzer to a single test tone of known level and confirm the reported values map to dB as assumed.

Related: [Index](INDEX.md) · [36 Loudness targets](36%20Loudness%20targets%20for%20a%20Roblox%20fighter.md) · [54 Roblox audio effects reference](54%20Roblox%20audio%20effects%20reference%20for%20combat.md) · [Audio review evidence and listening notes](../../Development%20Studies/Audio/Audio%20review%20evidence%20and%20listening%20notes.md)
