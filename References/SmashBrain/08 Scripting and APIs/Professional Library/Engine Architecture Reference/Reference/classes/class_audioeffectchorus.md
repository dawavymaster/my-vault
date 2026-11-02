---
title: "Godot 4.7 - AudioEffectChorus"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audioeffectchorus.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audioeffectchorus.rst) · [Unmodified local source](../../Source%20Files/classes/class_audioeffectchorus.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioEffectChorus


**Inherits:** [AudioEffect](class_audioeffect.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Adds a chorus audio effect to an audio bus.

Gives the impression of multiple audio sources.



## Description


A "chorus" effect creates multiple copies of the original audio (called "voices") with variations in pitch, and layers on top of the original, giving the impression that the sound comes from multiple sources. This creates spectral and spatial movement.

Each voice is played a short period of time after the original audio, controlled by `delay`. An internal low-frequency oscillator (LFO) controls their pitch, and `depth` controls the LFO's maximum amount.

In the real world, this kind of effect is found in pianos, choirs, and instrument ensembles.

This effect can also be used to widen mono audio and make digital sounds have a more natural or analog quality.



## Tutorials


- [Audio buses](../tutorials/audio/audio_buses.md)

- [Audio effects](../tutorials/audio/audio_effects.md)



## Properties




```text
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`dry<class_AudioEffectChorus_property_dry>`                             | ``1.0``    |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/1/cutoff_hz<class_AudioEffectChorus_property_voice/1/cutoff_hz>` | ``8000.0`` |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/1/delay_ms<class_AudioEffectChorus_property_voice/1/delay_ms>`   | ``15.0``   |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/1/depth_ms<class_AudioEffectChorus_property_voice/1/depth_ms>`   | ``2.0``    |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/1/level_db<class_AudioEffectChorus_property_voice/1/level_db>`   | ``0.0``    |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/1/pan<class_AudioEffectChorus_property_voice/1/pan>`             | ``-0.5``   |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/1/rate_hz<class_AudioEffectChorus_property_voice/1/rate_hz>`     | ``0.8``    |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/2/cutoff_hz<class_AudioEffectChorus_property_voice/2/cutoff_hz>` | ``8000.0`` |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/2/delay_ms<class_AudioEffectChorus_property_voice/2/delay_ms>`   | ``20.0``   |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/2/depth_ms<class_AudioEffectChorus_property_voice/2/depth_ms>`   | ``3.0``    |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/2/level_db<class_AudioEffectChorus_property_voice/2/level_db>`   | ``0.0``    |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/2/pan<class_AudioEffectChorus_property_voice/2/pan>`             | ``0.5``    |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/2/rate_hz<class_AudioEffectChorus_property_voice/2/rate_hz>`     | ``1.2``    |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/3/cutoff_hz<class_AudioEffectChorus_property_voice/3/cutoff_hz>` |            |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/3/delay_ms<class_AudioEffectChorus_property_voice/3/delay_ms>`   |            |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/3/depth_ms<class_AudioEffectChorus_property_voice/3/depth_ms>`   |            |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/3/level_db<class_AudioEffectChorus_property_voice/3/level_db>`   |            |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/3/pan<class_AudioEffectChorus_property_voice/3/pan>`             |            |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/3/rate_hz<class_AudioEffectChorus_property_voice/3/rate_hz>`     |            |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/4/cutoff_hz<class_AudioEffectChorus_property_voice/4/cutoff_hz>` |            |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/4/delay_ms<class_AudioEffectChorus_property_voice/4/delay_ms>`   |            |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/4/depth_ms<class_AudioEffectChorus_property_voice/4/depth_ms>`   |            |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/4/level_db<class_AudioEffectChorus_property_voice/4/level_db>`   |            |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/4/pan<class_AudioEffectChorus_property_voice/4/pan>`             |            |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`voice/4/rate_hz<class_AudioEffectChorus_property_voice/4/rate_hz>`     |            |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`int<class_int>`     | :ref:`voice_count<class_AudioEffectChorus_property_voice_count>`             | ``2``      |
+---------------------------+------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>` | :ref:`wet<class_AudioEffectChorus_property_wet>`                             | ``0.5``    |
+---------------------------+------------------------------------------------------------------------------+------------+
```




## Methods




```text
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_voice_cutoff_hz<class_AudioEffectChorus_method_get_voice_cutoff_hz>`\ (\ voice_idx\: :ref:`int<class_int>`\ ) |const|                                |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_voice_delay_ms<class_AudioEffectChorus_method_get_voice_delay_ms>`\ (\ voice_idx\: :ref:`int<class_int>`\ ) |const|                                  |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_voice_depth_ms<class_AudioEffectChorus_method_get_voice_depth_ms>`\ (\ voice_idx\: :ref:`int<class_int>`\ ) |const|                                  |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_voice_level_db<class_AudioEffectChorus_method_get_voice_level_db>`\ (\ voice_idx\: :ref:`int<class_int>`\ ) |const|                                  |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_voice_pan<class_AudioEffectChorus_method_get_voice_pan>`\ (\ voice_idx\: :ref:`int<class_int>`\ ) |const|                                            |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_voice_rate_hz<class_AudioEffectChorus_method_get_voice_rate_hz>`\ (\ voice_idx\: :ref:`int<class_int>`\ ) |const|                                    |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_voice_cutoff_hz<class_AudioEffectChorus_method_set_voice_cutoff_hz>`\ (\ voice_idx\: :ref:`int<class_int>`, cutoff_hz\: :ref:`float<class_float>`\ ) |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_voice_delay_ms<class_AudioEffectChorus_method_set_voice_delay_ms>`\ (\ voice_idx\: :ref:`int<class_int>`, delay_ms\: :ref:`float<class_float>`\ )    |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_voice_depth_ms<class_AudioEffectChorus_method_set_voice_depth_ms>`\ (\ voice_idx\: :ref:`int<class_int>`, depth_ms\: :ref:`float<class_float>`\ )    |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_voice_level_db<class_AudioEffectChorus_method_set_voice_level_db>`\ (\ voice_idx\: :ref:`int<class_int>`, level_db\: :ref:`float<class_float>`\ )    |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_voice_pan<class_AudioEffectChorus_method_set_voice_pan>`\ (\ voice_idx\: :ref:`int<class_int>`, pan\: :ref:`float<class_float>`\ )                   |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_voice_rate_hz<class_AudioEffectChorus_method_set_voice_rate_hz>`\ (\ voice_idx\: :ref:`int<class_int>`, rate_hz\: :ref:`float<class_float>`\ )       |
+---------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_dry**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_dry**\ (\ )

The volume ratio of the original audio. Value can range from 0 to 1.


----





- |void| **set_voice_cutoff_hz**\ (\ voice_idx\: [int](class_int.md), cutoff_hz\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_cutoff_hz**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The frequency threshold of the voice's low-pass filter in Hz.


----





- |void| **set_voice_delay_ms**\ (\ voice_idx\: [int](class_int.md), delay_ms\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_delay_ms**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The delay of the voice in milliseconds, compared to the original audio.


----





- |void| **set_voice_depth_ms**\ (\ voice_idx\: [int](class_int.md), depth_ms\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_depth_ms**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The depth of the voice's low-frequency oscillator in milliseconds.


----





- |void| **set_voice_level_db**\ (\ voice_idx\: [int](class_int.md), level_db\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_level_db**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The gain of the voice in dB.


----





- |void| **set_voice_pan**\ (\ voice_idx\: [int](class_int.md), pan\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_pan**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The pan position of the voice.


----





- |void| **set_voice_rate_hz**\ (\ voice_idx\: [int](class_int.md), rate_hz\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_rate_hz**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The rate of the voice's low-frequency oscillator in Hz.


----





- |void| **set_voice_cutoff_hz**\ (\ voice_idx\: [int](class_int.md), cutoff_hz\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_cutoff_hz**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The frequency threshold of the voice's low-pass filter in Hz.


----





- |void| **set_voice_delay_ms**\ (\ voice_idx\: [int](class_int.md), delay_ms\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_delay_ms**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The delay of the voice in milliseconds, compared to the original audio.


----





- |void| **set_voice_depth_ms**\ (\ voice_idx\: [int](class_int.md), depth_ms\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_depth_ms**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The depth of the voice's low-frequency oscillator in milliseconds.


----





- |void| **set_voice_level_db**\ (\ voice_idx\: [int](class_int.md), level_db\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_level_db**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The gain of the voice in dB.


----





- |void| **set_voice_pan**\ (\ voice_idx\: [int](class_int.md), pan\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_pan**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The pan position of the voice.


----





- |void| **set_voice_rate_hz**\ (\ voice_idx\: [int](class_int.md), rate_hz\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_rate_hz**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The rate of the voice's low-frequency oscillator in Hz.


----





- |void| **set_voice_cutoff_hz**\ (\ voice_idx\: [int](class_int.md), cutoff_hz\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_cutoff_hz**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The frequency threshold of the voice's low-pass filter in Hz.


----





- |void| **set_voice_delay_ms**\ (\ voice_idx\: [int](class_int.md), delay_ms\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_delay_ms**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The delay of the voice in milliseconds, compared to the original audio.


----





- |void| **set_voice_depth_ms**\ (\ voice_idx\: [int](class_int.md), depth_ms\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_depth_ms**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The depth of the voice's low-frequency oscillator in milliseconds.


----





- |void| **set_voice_level_db**\ (\ voice_idx\: [int](class_int.md), level_db\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_level_db**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The gain of the voice in dB.


----





- |void| **set_voice_pan**\ (\ voice_idx\: [int](class_int.md), pan\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_pan**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The pan position of the voice.


----





- |void| **set_voice_rate_hz**\ (\ voice_idx\: [int](class_int.md), rate_hz\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_rate_hz**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The rate of the voice's low-frequency oscillator in Hz.


----





- |void| **set_voice_cutoff_hz**\ (\ voice_idx\: [int](class_int.md), cutoff_hz\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_cutoff_hz**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The frequency threshold of the voice's low-pass filter in Hz.


----





- |void| **set_voice_delay_ms**\ (\ voice_idx\: [int](class_int.md), delay_ms\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_delay_ms**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The delay of the voice in milliseconds, compared to the original audio.


----





- |void| **set_voice_depth_ms**\ (\ voice_idx\: [int](class_int.md), depth_ms\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_depth_ms**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The depth of the voice's low-frequency oscillator in milliseconds.


----





- |void| **set_voice_level_db**\ (\ voice_idx\: [int](class_int.md), level_db\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_level_db**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The gain of the voice in dB.


----





- |void| **set_voice_pan**\ (\ voice_idx\: [int](class_int.md), pan\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_pan**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The pan position of the voice.


----





- |void| **set_voice_rate_hz**\ (\ voice_idx\: [int](class_int.md), rate_hz\: [float](class_float.md)\ )
- [float](class_float.md) **get_voice_rate_hz**\ (\ voice_idx\: [int](class_int.md)\ ) |const|

The rate of the voice's low-frequency oscillator in Hz.


----





- |void| **set_voice_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_voice_count**\ (\ )

The number of voices in the effect. Value can range from 1 to 4.


----





- |void| **set_wet**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_wet**\ (\ )

The volume ratio of all voices. Value can range from 0 to 1.


----



## Method Descriptions





Returns the frequency threshold of a given `voice_idx`'s low-pass filter in Hz. Frequencies above this value are removed from the voice.


----




Returns the delay of a given `voice_idx` in milliseconds, compared to the original audio.


----




Returns the depth of a given `voice_idx`'s low-frequency oscillator in milliseconds.


----




Returns the gain of a given `voice_idx` in dB.


----




Returns the pan position of a given `voice_idx`. Negative values mean the left channel, positive mean the right.


----




Returns the rate of a given `voice_idx`'s low-frequency oscillator in Hz.


----



|void| **set_voice_cutoff_hz**\ (\ voice_idx\: [int](class_int.md), cutoff_hz\: [float](class_float.md)\ ) `🔗`

Sets the frequency threshold of a given `voice_idx`'s low-pass filter in Hz. Frequencies above `cutoff_hz` are removed from `voice_idx`. Value can range from 1 to 20500.


----



|void| **set_voice_delay_ms**\ (\ voice_idx\: [int](class_int.md), delay_ms\: [float](class_float.md)\ ) `🔗`

Sets the delay of a given `voice_idx` in milliseconds, compared to the original audio. Value can range from 0 to 50.


----



|void| **set_voice_depth_ms**\ (\ voice_idx\: [int](class_int.md), depth_ms\: [float](class_float.md)\ ) `🔗`

Sets the depth of a given `voice_idx`'s low-frequency oscillator in milliseconds. Value can range from 0 to 20.


----



|void| **set_voice_level_db**\ (\ voice_idx\: [int](class_int.md), level_db\: [float](class_float.md)\ ) `🔗`

Sets the gain of a given `voice_idx` in dB. Value can range from -60 to 24.


----



|void| **set_voice_pan**\ (\ voice_idx\: [int](class_int.md), pan\: [float](class_float.md)\ ) `🔗`

Sets the pan position of a given `voice_idx`. Negative values pan the sound to the left, positive pan to the right. Value can range from -1 to 1.


----



|void| **set_voice_rate_hz**\ (\ voice_idx\: [int](class_int.md), rate_hz\: [float](class_float.md)\ ) `🔗`

Sets the rate of a given `voice_idx`'s low-frequency oscillator in Hz. Value can range from 0.1 to 20.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [AudioEffect](class_audioeffect.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [float](class_float.md) · [int](class_int.md) · [Audio buses](../tutorials/audio/audio_buses.md) · [Audio effects](../tutorials/audio/audio_effects.md)
