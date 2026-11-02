---
title: "Godot 4.7 - AudioEffectHardLimiter"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audioeffecthardlimiter.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audioeffecthardlimiter.rst) · [Unmodified local source](../../Source%20Files/classes/class_audioeffecthardlimiter.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioEffectHardLimiter


**Inherits:** [AudioEffect](class_audioeffect.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Adds a limiter audio effect to an audio bus.

Prevents audio signals from exceeding a specified volume level.



## Description


A "limiter" disallows audio signals from exceeding a given volume threshold level in dB. Hard limiters predict volume peaks, and will smoothly apply gain reduction when a peak crosses the ceiling threshold level to prevent clipping. It preserves the waveform and prevents it from crossing the ceiling threshold level. Adding one in the Master bus is recommended as a safety measure to prevent sudden volume peaks from occurring, and to prevent distortion caused by clipping, when the volume exceeds 0 dB.

If clipping is desired, consider [AudioEffectDistortion.MODE_CLIP](class_audioeffectdistortion.md).



## Tutorials


- [Audio buses](../tutorials/audio/audio_buses.md)

- [Audio effects](../tutorials/audio/audio_effects.md)



## Properties




```text
+---------------------------+-----------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`ceiling_db<class_AudioEffectHardLimiter_property_ceiling_db>`   | ``-0.3`` |
+---------------------------+-----------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`pre_gain_db<class_AudioEffectHardLimiter_property_pre_gain_db>` | ``0.0``  |
+---------------------------+-----------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`release<class_AudioEffectHardLimiter_property_release>`         | ``0.1``  |
+---------------------------+-----------------------------------------------------------------------+----------+
```



----



## Property Descriptions






- |void| **set_ceiling_db**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_ceiling_db**\ (\ )

The waveform's maximum allowed value, in dB. This value can range from -24 to 0.

The default value of -0.3 prevents potential inter-sample peaks (ISP) from crossing over 0 dB, which can cause slight distortion on some older hardware.


----





- |void| **set_pre_gain_db**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_pre_gain_db**\ (\ )

Gain before limiting, in dB. Value can range from -24 to 24.


----





- |void| **set_release**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_release**\ (\ )

Time it takes in seconds for the gain reduction to fully release. Value can range from 0.01 to 3.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [AudioEffect](class_audioeffect.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AudioEffectDistortion](class_audioeffectdistortion.md) · [float](class_float.md) · [Audio buses](../tutorials/audio/audio_buses.md) · [Audio effects](../tutorials/audio/audio_effects.md)
