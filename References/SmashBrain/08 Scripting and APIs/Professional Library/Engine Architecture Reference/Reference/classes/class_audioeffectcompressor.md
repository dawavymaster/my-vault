---
title: "Godot 4.7 - AudioEffectCompressor"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audioeffectcompressor.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audioeffectcompressor.rst) · [Unmodified local source](../../Source%20Files/classes/class_audioeffectcompressor.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioEffectCompressor


**Inherits:** [AudioEffect](class_audioeffect.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Adds a downward compressor audio effect to an audio bus.

Allows control of the dynamic range via a volume threshold and timing controls.



## Description


A "compressor" decreases the volume of sounds when it exceeds a certain volume threshold level.

A compressor can have many uses in a mix:

- To compress the whole volume in the Master bus (although an [AudioEffectHardLimiter](class_audioeffecthardlimiter.md) is probably better).

- To ensure balance of voice audio clips.

- To sidechain, using another bus as a trigger. This decreases the volume of the bus it is attached to, by using the volume from another audio bus for threshold detection. This technique is common in video game mixing to decrease the volume of music and SFX while voices are being heard. This effect is also known as "ducking".

- To accentuate transients by using a long attack, letting sounds exceed the volume threshold level for a short period before compressing them. This can be used to make SFX more punchy.



## Tutorials


- [Audio buses](../tutorials/audio/audio_buses.md)

- [Audio effects](../tutorials/audio/audio_effects.md)



## Properties




```text
+-------------------------------------+--------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`           | :ref:`attack_us<class_AudioEffectCompressor_property_attack_us>`   | ``20.0``  |
+-------------------------------------+--------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`           | :ref:`gain<class_AudioEffectCompressor_property_gain>`             | ``0.0``   |
+-------------------------------------+--------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`           | :ref:`mix<class_AudioEffectCompressor_property_mix>`               | ``1.0``   |
+-------------------------------------+--------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`           | :ref:`ratio<class_AudioEffectCompressor_property_ratio>`           | ``4.0``   |
+-------------------------------------+--------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`           | :ref:`release_ms<class_AudioEffectCompressor_property_release_ms>` | ``250.0`` |
+-------------------------------------+--------------------------------------------------------------------+-----------+
| :ref:`StringName<class_StringName>` | :ref:`sidechain<class_AudioEffectCompressor_property_sidechain>`   | ``&""``   |
+-------------------------------------+--------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`           | :ref:`threshold<class_AudioEffectCompressor_property_threshold>`   | ``0.0``   |
+-------------------------------------+--------------------------------------------------------------------+-----------+
```



----



## Property Descriptions






- |void| **set_attack_us**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_attack_us**\ (\ )

Compressor's reaction time when the audio exceeds the volume threshold level, in microseconds. Value can range from 20 to 2000.


----





- |void| **set_gain**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_gain**\ (\ )

Gain of the audio signal, in dB. Value can range from -20 to 20.


----





- |void| **set_mix**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_mix**\ (\ )

Balance between the original audio and the compressed audio. Value can range from 0 (totally dry) to 1 (totally wet).


----





- |void| **set_ratio**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_ratio**\ (\ )

Amount of compression applied to the audio once it passes the volume threshold level. The higher the ratio, the stronger the compression applied to audio signals that pass the volume threshold level. Value can range from 1 to 48.


----





- |void| **set_release_ms**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_release_ms**\ (\ )

Compressor's delay time to stop decreasing the volume after the it falls below the volume threshold level, in milliseconds. Value can range from 20 to 2000.


----





- |void| **set_sidechain**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_sidechain**\ (\ )

Audio bus to use for the volume threshold detection.


----





- |void| **set_threshold**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_threshold**\ (\ )

The volume level above which compression is applied to the audio, in dB. Value can range from -60 to 0.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [AudioEffect](class_audioeffect.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AudioEffectHardLimiter](class_audioeffecthardlimiter.md) · [float](class_float.md) · [StringName](class_stringname.md) · [Audio buses](../tutorials/audio/audio_buses.md) · [Audio effects](../tutorials/audio/audio_effects.md)
