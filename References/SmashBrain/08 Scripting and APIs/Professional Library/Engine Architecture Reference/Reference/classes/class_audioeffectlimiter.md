---
title: "Godot 4.7 - AudioEffectLimiter"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audioeffectlimiter.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audioeffectlimiter.rst) · [Unmodified local source](../../Source%20Files/classes/class_audioeffectlimiter.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioEffectLimiter


**Deprecated:** Use [AudioEffectHardLimiter](class_audioeffecthardlimiter.md) instead.

**Inherits:** [AudioEffect](class_audioeffect.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Adds a soft-clip limiter audio effect to an audio bus.



## Description


A "limiter" is an audio effect designed to stop audio signals from exceeding a specified volume threshold level, and usually works by decreasing the volume or soft-clipping the audio. Adding one in the Master bus is always recommended to prevent clipping when the volume goes above 0 dB.

Soft clipping starts to decrease the peaks a little below the volume threshold level and progressively increases its effect as the input volume increases such that the threshold level is never exceeded.

If hard clipping is desired, consider [AudioEffectDistortion.MODE_CLIP](class_audioeffectdistortion.md).



## Tutorials


- [Audio buses](../tutorials/audio/audio_buses.md)

- [Audio effects](../tutorials/audio/audio_effects.md)



## Properties




```text
+---------------------------+---------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`ceiling_db<class_AudioEffectLimiter_property_ceiling_db>`           | ``-0.1`` |
+---------------------------+---------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`soft_clip_db<class_AudioEffectLimiter_property_soft_clip_db>`       | ``2.0``  |
+---------------------------+---------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`soft_clip_ratio<class_AudioEffectLimiter_property_soft_clip_ratio>` | ``10.0`` |
+---------------------------+---------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`threshold_db<class_AudioEffectLimiter_property_threshold_db>`       | ``0.0``  |
+---------------------------+---------------------------------------------------------------------------+----------+
```



----



## Property Descriptions






- |void| **set_ceiling_db**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_ceiling_db**\ (\ )

The waveform's maximum allowed value, in dB. Value can range from -20 to -0.1.


----





- |void| **set_soft_clip_db**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_soft_clip_db**\ (\ )

Modifies the volume of the limited waves, in dB. Value can range from 0 to 6.


----





- |void| **set_soft_clip_ratio**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_soft_clip_ratio**\ (\ )

This property has no effect on the audio. Use [AudioEffectHardLimiter](class_audioeffecthardlimiter.md) instead, as this Limiter effect is deprecated.


----





- |void| **set_threshold_db**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_threshold_db**\ (\ )

The volume threshold level from which the limiter begins to be active, in dB. Value can range from -30 to 0.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [AudioEffectHardLimiter](class_audioeffecthardlimiter.md) · [AudioEffect](class_audioeffect.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AudioEffectDistortion](class_audioeffectdistortion.md) · [float](class_float.md) · [Audio buses](../tutorials/audio/audio_buses.md) · [Audio effects](../tutorials/audio/audio_effects.md)
