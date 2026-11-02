---
title: Roblox audio effects reference for combat
tags: [research, audio, roblox, effects, api]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Roblox audio effects reference for combat

**Purpose:** list each Roblox audio effect with its key properties and a concrete SMASH use, so effects are chosen on purpose.

## Mechanism
Effects sit between a producer and a consumer and modify the stream non-destructively. Several players can be wired through one effect (shared settings), and several effects can be chained; **order changes the result**. Every effect has `Bypass`.

| Effect | Key properties (documented ranges where given) | SMASH use |
|---|---|---|
| AudioFader | Volume (multiplier) | bus levels, ducks, threat weighting |
| AudioCompressor | Threshold -60..0 dB, Ratio 1..50, Attack 0.0001..0.5 s, Release 0.01..5 s, MakeupGain -30..30 dB; Input + Sidechain pins | voice-over-music duck, night mode |
| AudioLimiter | MaxLevel -12..0 dB, Release 0.001..1 s | master safety limiter (e.g. MaxLevel -1) |
| AudioEqualizer | LowGain, MidGain, HighGain, MidRange | underwater/stunned muffle, map tone |
| AudioFilter | FilterType (Peak, Low/HighShelf, Lowpass6/12/24/48dB, Highpass12/24/48dB, Bandpass, Notch), Frequency, Gain, Q; GetGainAt | pre-impact low-pass sweep, radio voice band-pass, high-pass small cues |
| AudioReverb | DecayTime, Density, Diffusion, DryLevel, WetLevel, Early/LateDelayTime, HighCutFrequency, LowShelf*, ReferenceFrequency, DecayRatio | map acoustics |
| AudioEcho | delay with decaying repeats | spectral/god voice tails |
| AudioChorus | layered detuned copies | robot/multi-voice |
| AudioFlanger | swept comb | sci-fi energy loops |
| AudioDistortion | Level | radio grit, rage mode, harmonic weight for phones |
| AudioPitchShifter | Pitch (multiplier), WindowSize | pitch without speed change (latency: avoid on transients) |
| AudioTremolo | volume wobble | shields, unstable energy |
| AudioGate | Threshold (range), Attack, Release | cleaning mic input (not combat) |
| AudioAnalyzer | PeakLevel, RmsLevel, SpectrumEnabled, GetSpectrum, WindowSize | debugging levels in Studio |

## Application to Smash Universe
Default chain at the master: `[buses] -> Master AudioFader -> AudioLimiter (MaxLevel about -1 dB, Release about 0.1 s) -> AudioDeviceOutput`. The limiter should rarely engage; if an AudioAnalyzer shows it working constantly, fix levels upstream.

Keep live effects few: each effect instance processes audio continuously. Bake character processing into files ([51](51%20Voice%20processing%20for%20character%20types.md)); use live effects for context (muffle, radio, ducks, map reverb).

## Failure checklist
- [ ] Limiter used as a loudness maximiser.
- [ ] PitchShifter on M1 transients (late hits).
- [ ] Reverb on everything.
- [ ] Effect order not documented (results differ by order).
- [ ] Effects created per sound instead of per bus.

## Sources
- [Roblox audio effects guide](https://create.roblox.com/docs/audio/effects): read in full.
- [Roblox API YAML for each effect class and AudioFilterType enum](https://github.com/Roblox/creator-docs/tree/main/content/en-us/reference/engine): read via extracted summaries (ranges for Compressor and Limiter from their property descriptions).

## Evidence limits
Ranges listed only where the docs stated them; CPU cost per effect not measured.

## Next exercise
Build the master chain in an offline place and log `AudioAnalyzer.PeakLevel` before and after the limiter during a 12-bot fight.

Related: [Index](INDEX.md) · [35 Sidechain ducking](35%20Sidechain%20ducking%20with%20AudioCompressor.md) · [43 Map acoustics](43%20Map%20acoustics%20reverb%20and%20occlusion.md) · [58 AudioAnalyzer as a meter](58%20AudioAnalyzer%20and%20GetWaveformAsync%20as%20meters.md)
