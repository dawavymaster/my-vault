---
title: "Godot 4.7 - AudioEffectSpectrumAnalyzer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audioeffectspectrumanalyzer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audioeffectspectrumanalyzer.rst) · [Unmodified local source](../../Source%20Files/classes/class_audioeffectspectrumanalyzer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioEffectSpectrumAnalyzer


**Inherits:** [AudioEffect](class_audioeffect.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Creates an [AudioEffectInstance](https://docs.godotengine.org/en/4.7/classes/class_audioeffectinstance.html) which performs frequency analysis and exposes results to be accessed in real-time.



## Description


Calculates a Fourier Transform of the audio signal. This effect does not alter the audio. Can be used for creating real-time audio visualizations, like a spectrogram.

This resource configures an [AudioEffectSpectrumAnalyzerInstance](https://docs.godotengine.org/en/4.7/classes/class_audioeffectspectrumanalyzerinstance.html), which performs the actual analysis at runtime. An instance should be obtained with [AudioServer.get_bus_effect_instance()](class_audioserver.md) to make use of this effect.



## Tutorials


- [Audio buses](../tutorials/audio/audio_buses.md)

- [Audio effects](../tutorials/audio/audio_effects.md)

- [Audio Spectrum Visualizer Demo](https://godotengine.org/asset-library/asset/2762)



## Properties




```text
+----------------------------------------------------------+--------------------------------------------------------------------------------+---------+
| :ref:`float<class_float>`                                | :ref:`buffer_length<class_AudioEffectSpectrumAnalyzer_property_buffer_length>` | ``2.0`` |
+----------------------------------------------------------+--------------------------------------------------------------------------------+---------+
| :ref:`FFTSize<enum_AudioEffectSpectrumAnalyzer_FFTSize>` | :ref:`fft_size<class_AudioEffectSpectrumAnalyzer_property_fft_size>`           | ``2``   |
+----------------------------------------------------------+--------------------------------------------------------------------------------+---------+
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






- |void| **set_buffer_length**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_buffer_length**\ (\ )

The length of the buffer to keep, in seconds. Higher values keep data around for longer, but require more memory. Value can range from 0.1 to 4.


----





- |void| **set_fft_size**\ (\ value\: `FFTSize`\ )
- `FFTSize` **get_fft_size**\ (\ )

The size of the [Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) buffer. Higher values smooth out the spectrum analysis over time, but have greater latency. The effects of this higher latency are especially noticeable with sudden amplitude changes.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [AudioEffect](class_audioeffect.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AudioServer](class_audioserver.md) · [float](class_float.md) · [Audio buses](../tutorials/audio/audio_buses.md) · [Audio effects](../tutorials/audio/audio_effects.md)
