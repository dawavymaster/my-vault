---
title: "Godot 4.7 - AudioEffectPitchShift"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audioeffectpitchshift.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audioeffectpitchshift.rst) · [Unmodified local source](../../Source%20Files/classes/class_audioeffectpitchshift.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioEffectPitchShift


**Inherits:** [AudioEffect](class_audioeffect.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Adds a pitch-shifting audio effect to an audio bus.

Raises or lowers the pitch of the input audio.



## Description


Allows modulation of pitch without modifying speed. All frequencies can be raised or lowered with minimal effect on transients.



## Tutorials


- [Audio buses](../tutorials/audio/audio_buses.md)

- [Audio effects](../tutorials/audio/audio_effects.md)



## Properties




```text
+----------------------------------------------------+------------------------------------------------------------------------+---------+
| :ref:`FFTSize<enum_AudioEffectPitchShift_FFTSize>` | :ref:`fft_size<class_AudioEffectPitchShift_property_fft_size>`         | ``3``   |
+----------------------------------------------------+------------------------------------------------------------------------+---------+
| :ref:`int<class_int>`                              | :ref:`oversampling<class_AudioEffectPitchShift_property_oversampling>` | ``4``   |
+----------------------------------------------------+------------------------------------------------------------------------+---------+
| :ref:`float<class_float>`                          | :ref:`pitch_scale<class_AudioEffectPitchShift_property_pitch_scale>`   | ``1.0`` |
+----------------------------------------------------+------------------------------------------------------------------------+---------+
```



----



## Enumerations




enum **FFTSize**: `🔗`




Use a buffer of 256 samples for the Fast Fourier transform. Lowest latency, but least stable over time.




Use a buffer of 512 samples for the Fast Fourier transform. Low latency, but less stable over time.




Use a buffer of 1024 samples for the Fast Fourier transform. This is a compromise between latency and stability over time.




Use a buffer of 2048 samples for the Fast Fourier transform. High latency, but stable over time.




Use a buffer of 4096 samples for the Fast Fourier transform. Highest latency, but most stable over time.




Represents the size of the `FFTSize` enum.


----



## Property Descriptions






- |void| **set_fft_size**\ (\ value\: `FFTSize`\ )
- `FFTSize` **get_fft_size**\ (\ )

The size of the [Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) buffer. Higher values smooth out the effect over time, but have greater latency. The effects of this higher latency are especially noticeable on audio signals that have sudden amplitude changes.


----





- |void| **set_oversampling**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_oversampling**\ (\ )

The oversampling factor to use. Higher values result in better quality, but are more demanding on the CPU and may cause audio cracking if the CPU can't keep up.


----





- |void| **set_pitch_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_pitch_scale**\ (\ )

The pitch scale to use. `1.0` is the default pitch and plays sounds unaffected. `pitch_scale` can range from 0 (infinitely low pitch, inaudible) to 16 (16 times higher than the initial pitch).

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [AudioEffect](class_audioeffect.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [int](class_int.md) · [float](class_float.md) · [Audio buses](../tutorials/audio/audio_buses.md) · [Audio effects](../tutorials/audio/audio_effects.md)
