---
title: AudioFilterType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AudioFilterType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AudioFilterType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AudioFilterType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AudioFilterType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Filter types used for [AudioFilter](../classes/AudioFilter.md) instances.


Families of curves that [AudioFilter](../classes/AudioFilter.md) can use to process incoming audio.
Each filter type is applied at a specified
[Frequency](../classes/AudioFilter.md) and may be shaped by additional
[Gain](../classes/AudioFilter.md) or [Q](../classes/AudioFilter.md) parameters.


## Items

### Peak

Filter that boosts or reduces sound near a specified
[Frequency](../classes/AudioFilter.md).


**Value:** 0

### LowShelf

Filter that boosts or reduces sound below a specified
[Frequency](../classes/AudioFilter.md).


**Value:** 1

### HighShelf

Filter that boosts or reduces sound above a specified
[Frequency](../classes/AudioFilter.md).


**Value:** 2

### Lowpass12dB

Filter that cuts sound above a specified
[Frequency](../classes/AudioFilter.md), at a slope of -12dB/octave.


**Value:** 3

### Lowpass24dB

Filter that cuts sound above a specified
[Frequency](../classes/AudioFilter.md), at a slope of -24dB/octave.


**Value:** 4

### Lowpass48dB

Filter that cuts sound above a specified
[Frequency](../classes/AudioFilter.md), at a slope of -48dB/octave.


**Value:** 5

### Highpass12dB

Filter that cuts sound below a specified
[Frequency](../classes/AudioFilter.md), at a slope of -12dB/octave.


**Value:** 6

### Highpass24dB

Filter that cuts sound below a specified
[Frequency](../classes/AudioFilter.md), at a slope of -24dB/octave.


**Value:** 7

### Highpass48dB

Filter that cuts sound below a specified
[Frequency](../classes/AudioFilter.md), at a slope of -48dB/octave.


**Value:** 8

### Bandpass

Filter that only allows sound near a specified
[Frequency](../classes/AudioFilter.md) to be heard.


**Value:** 9

### Notch

Filter that cuts sound near a specified
[Frequency](../classes/AudioFilter.md).


**Value:** 10

### Lowpass6dB

Filter that cuts sound above a specified
[Frequency](../classes/AudioFilter.md), at a slope of -6dB/octave.


**Value:** 11

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
