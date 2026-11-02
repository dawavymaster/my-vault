---
title: "Sample Sound Frequencies Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/sound/sample_sound_frequencies.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/sound/sample_sound_frequencies.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/sound/sample_sound_frequencies.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Sample Sound Frequencies
Reference anchor: `bpy.types.GeometryNodeSampleSoundFrequencies`. ^rst-187e61df29f258ec

# Sample Sound Frequencies Node

Section anchor. ^rst-815ceedbb9b8a6a5

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSampleSoundFrequencies.webp).
> Figure option: :align: center
> Figure option: :alt: Sample Sound Frequencies node.
The *Sample Sound Frequencies* node retrieves the amplitude of a frequency range
from a sound data-block at a given point in time.

This can be used to drive animations, procedural effects, or geometry based on
the intensity of specific frequency bands in an audio file.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Sound**
The sound data-block to sample.

**Time**
The time, in seconds, at which to sample the sound.

**All Channels**
Mix all audio channels together before sampling.

For example, a stereo sound is converted to a single mono signal.

**Channel**
The audio channel to sample when *All Channels* is disabled.

**Low**
The lower bound of the sampled frequency range, in Hertz.

**High**
The upper bound of the sampled frequency range, in Hertz.

### FFT

Section anchor. ^rst-d8c89a10c18caef2

Settings that control the Fourier transform used for frequency analysis.

**FFT Size**
The number of audio samples processed in each discrete Fourier transform.

Higher values provide better frequency resolution but lower time resolution.
Lower values provide better time resolution but lower frequency resolution.

:128: Very high time resolution with coarse frequency resolution.
:256: High time resolution with coarse frequency resolution.
:512: Balanced toward time resolution.
:1024: Moderate frequency and time resolution.
:2048: Good balance between frequency and time resolution.
:4096: Increased frequency resolution with reduced time resolution.
:8192: High frequency resolution for detailed spectral analysis.
:16384: Very high frequency resolution with low time resolution.
:32768: Maximum frequency resolution with the lowest time resolution.

**Window Function**
Applies a weighting function to the analyzed samples before performing the
Fourier transform. This reduces discontinuities at the edges of the sample
window, helping to reduce spectral artifacts.

- :Hann: General-purpose window with good frequency analysis characteristics.
- :Hamming: Similar to Hann with slightly different side-lobe behavior.
**:Blackman:**
Provides stronger suppression of spectral leakage at the cost of wider frequency peaks.
- :Rectangular: No windowing is applied.

## Outputs

Section anchor. ^rst-3b5f9b48b89df7c5

**Amplitude**
The summed amplitude of all frequencies within the specified frequency range.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/sound/sample_sound_frequencies.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/sound/sample_sound_frequencies.html)
