---
title: "Godot 4.7 - AudioEffectDistortion"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audioeffectdistortion.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audioeffectdistortion.rst) · [Unmodified local source](../../Source%20Files/classes/class_audioeffectdistortion.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioEffectDistortion


**Inherits:** [AudioEffect](class_audioeffect.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Adds a distortion audio effect to an audio bus.

Remaps audio samples using a nonlinear function to achieve a distorted sound.



## Description


A "distortion" effect modifies the waveform via a nonlinear mathematical function (see available ones in `Mode`), based on the amplitude of the waveform's samples.

**Note:** In a nonlinear function, an input sample at *x* amplitude value, will either have its amplitude increased or decreased to a *y* value, based on the function value at *x*, which is why even at the same `drive`, the output sound will vary depending on the input's volume. To change the volume while maintaining the output waveform, use `post_gain`.

In this effect, each type is a different nonlinear function. The different types available are: clip, atan, lofi (bitcrush), overdrive, and waveshape. Every distortion type available here is symmetric: negative amplitude values are affected the same way as positive ones.

Although distortion will always change frequency content, usually by introducing high harmonics, different distortion types offer a range of sound qualities; from "soft" and "warm", to "crunchy" and "abrasive".

For games, it can help simulate sound coming from some saturated device or speaker very efficiently. It can also help the audio stand out in a mix, by introducing higher frequencies and increasing the volume.

**Note:** Although usually imperceptible, an enabled distortion effect still changes the sound even when `drive` is set to 0. This is not a bug. If this behavior is undesirable, consider disabling the effect using [AudioServer.set_bus_effect_enabled()](class_audioserver.md).



## Tutorials


- [Audio buses](../tutorials/audio/audio_buses.md)

- [Audio effects](../tutorials/audio/audio_effects.md)



## Properties




```text
+----------------------------------------------+--------------------------------------------------------------------+-------------+
| :ref:`float<class_float>`                    | :ref:`drive<class_AudioEffectDistortion_property_drive>`           | ``0.0``     |
+----------------------------------------------+--------------------------------------------------------------------+-------------+
| :ref:`float<class_float>`                    | :ref:`keep_hf_hz<class_AudioEffectDistortion_property_keep_hf_hz>` | ``16000.0`` |
+----------------------------------------------+--------------------------------------------------------------------+-------------+
| :ref:`Mode<enum_AudioEffectDistortion_Mode>` | :ref:`mode<class_AudioEffectDistortion_property_mode>`             | ``0``       |
+----------------------------------------------+--------------------------------------------------------------------+-------------+
| :ref:`float<class_float>`                    | :ref:`post_gain<class_AudioEffectDistortion_property_post_gain>`   | ``0.0``     |
+----------------------------------------------+--------------------------------------------------------------------+-------------+
| :ref:`float<class_float>`                    | :ref:`pre_gain<class_AudioEffectDistortion_property_pre_gain>`     | ``0.0``     |
+----------------------------------------------+--------------------------------------------------------------------+-------------+
```



----



## Enumerations




enum **Mode**: `🔗`




Flattens the waveform at 0 dB in a sharp manner. `drive` increases amplitude of samples exponentially. This mode functions as a hard clipper if `drive` is set to 0, and is the only mode that clips audio signals at 0 dB.




Flattens the waveform in a smooth manner, following an arctangent curve. The audio decreases in volume, before flattening peaks to `PI * 4.0` (linear value), if it was normalized beforehand.




Decreases audio bit depth to achieve a low-resolution audio signal, going from 16-bit to 2-bit. Can be used to emulate the sound of early digital audio devices.




Emulates the warm distortion produced by a field effect transistor, which is commonly used in solid-state musical instrument amplifiers. `drive` has no effect in this mode.




Flattens the waveform in a smooth manner, until it reaches a sharp peak at `drive = 1`, following a generic absolute sigmoid function.


----



## Property Descriptions






- |void| **set_drive**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_drive**\ (\ )

Distortion intensity. Controls how much of the input audio is affected by the distortion curve by moving from a linear function to a nonlinear one. Value can range from 0 to 1.


----





- |void| **set_keep_hf_hz**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_keep_hf_hz**\ (\ )

High-pass filter, in Hz. Frequencies higher than this value will not be affected by the distortion. Value can range from 1 to 20000.


----





- |void| **set_mode**\ (\ value\: `Mode`\ )
- `Mode` **get_mode**\ (\ )

Distortion type. Changes the nonlinear function used to distort the waveform. See `Mode`.


----





- |void| **set_post_gain**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_post_gain**\ (\ )

Gain after the effect, in dB. Value can range from -80 to 24.


----





- |void| **set_pre_gain**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_pre_gain**\ (\ )

Gain before the effect, in dB. Value can range from -60 to 60.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [AudioEffect](class_audioeffect.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AudioServer](class_audioserver.md) · [float](class_float.md) · [Audio buses](../tutorials/audio/audio_buses.md) · [Audio effects](../tutorials/audio/audio_effects.md)
