---
title: "Godot 4.7 - AudioEffectDelay"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audioeffectdelay.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audioeffectdelay.rst) · [Unmodified local source](../../Source%20Files/classes/class_audioeffectdelay.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioEffectDelay


**Inherits:** [AudioEffect](class_audioeffect.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Adds a delay audio effect to an audio bus.

Emulates an echo by playing the input audio back after a period of time.



## Description


A "delay" effect plays the input audio signal back after a period of time. Each repetition is called a "delay tap" or simply "tap". Delay taps may be played back multiple times to create the sound of a repeating, decaying echo. Delay effects range from a subtle echo to a pronounced blending of previous sounds with new sounds.

See also [AudioEffectReverb](class_audioeffectreverb.md) for a blurry, continuous echo.



## Tutorials


- [Audio buses](../tutorials/audio/audio_buses.md)

- [Audio effects](../tutorials/audio/audio_effects.md)



## Properties




```text
+---------------------------+-----------------------------------------------------------------------------+-------------+
| :ref:`float<class_float>` | :ref:`dry<class_AudioEffectDelay_property_dry>`                             | ``1.0``     |
+---------------------------+-----------------------------------------------------------------------------+-------------+
| :ref:`bool<class_bool>`   | :ref:`feedback_active<class_AudioEffectDelay_property_feedback_active>`     | ``false``   |
+---------------------------+-----------------------------------------------------------------------------+-------------+
| :ref:`float<class_float>` | :ref:`feedback_delay_ms<class_AudioEffectDelay_property_feedback_delay_ms>` | ``340.0``   |
+---------------------------+-----------------------------------------------------------------------------+-------------+
| :ref:`float<class_float>` | :ref:`feedback_level_db<class_AudioEffectDelay_property_feedback_level_db>` | ``-6.0``    |
+---------------------------+-----------------------------------------------------------------------------+-------------+
| :ref:`float<class_float>` | :ref:`feedback_lowpass<class_AudioEffectDelay_property_feedback_lowpass>`   | ``16000.0`` |
+---------------------------+-----------------------------------------------------------------------------+-------------+
| :ref:`bool<class_bool>`   | :ref:`tap1_active<class_AudioEffectDelay_property_tap1_active>`             | ``true``    |
+---------------------------+-----------------------------------------------------------------------------+-------------+
| :ref:`float<class_float>` | :ref:`tap1_delay_ms<class_AudioEffectDelay_property_tap1_delay_ms>`         | ``250.0``   |
+---------------------------+-----------------------------------------------------------------------------+-------------+
| :ref:`float<class_float>` | :ref:`tap1_level_db<class_AudioEffectDelay_property_tap1_level_db>`         | ``-6.0``    |
+---------------------------+-----------------------------------------------------------------------------+-------------+
| :ref:`float<class_float>` | :ref:`tap1_pan<class_AudioEffectDelay_property_tap1_pan>`                   | ``0.2``     |
+---------------------------+-----------------------------------------------------------------------------+-------------+
| :ref:`bool<class_bool>`   | :ref:`tap2_active<class_AudioEffectDelay_property_tap2_active>`             | ``true``    |
+---------------------------+-----------------------------------------------------------------------------+-------------+
| :ref:`float<class_float>` | :ref:`tap2_delay_ms<class_AudioEffectDelay_property_tap2_delay_ms>`         | ``500.0``   |
+---------------------------+-----------------------------------------------------------------------------+-------------+
| :ref:`float<class_float>` | :ref:`tap2_level_db<class_AudioEffectDelay_property_tap2_level_db>`         | ``-12.0``   |
+---------------------------+-----------------------------------------------------------------------------+-------------+
| :ref:`float<class_float>` | :ref:`tap2_pan<class_AudioEffectDelay_property_tap2_pan>`                   | ``-0.4``    |
+---------------------------+-----------------------------------------------------------------------------+-------------+
```



----



## Property Descriptions






- |void| **set_dry**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_dry**\ (\ )

The volume ratio of the original audio. Value can range from 0 to 1.


----





- |void| **set_feedback_active**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_feedback_active**\ (\ )

If `true`, feedback is enabled, repeating taps after they are played.


----





- |void| **set_feedback_delay_ms**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_feedback_delay_ms**\ (\ )

Feedback delay time in milliseconds. Value can range from 0 to 1500.


----





- |void| **set_feedback_level_db**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_feedback_level_db**\ (\ )

Gain for feedback, in dB. Value can range from -60 to 0.


----





- |void| **set_feedback_lowpass**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_feedback_lowpass**\ (\ )

Low-pass filter for feedback, in Hz. Frequencies above this value are filtered out. Value can range from 1 to 16000.


----





- |void| **set_tap1_active**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_tap1_active**\ (\ )

If `true`, the first tap will be enabled.


----





- |void| **set_tap1_delay_ms**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_tap1_delay_ms**\ (\ )

First tap delay time in milliseconds, compared to the original audio. Value can range from 0 to 1500.


----





- |void| **set_tap1_level_db**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_tap1_level_db**\ (\ )

Gain for the first tap, in dB. Value can range from -60 to 0.


----





- |void| **set_tap1_pan**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_tap1_pan**\ (\ )

Pan position for the first tap. Negative values pan the sound to the left, positive pan to the right. Value can range from -1 to 1.


----





- |void| **set_tap2_active**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_tap2_active**\ (\ )

If `true`, the second tap will be enabled.


----





- |void| **set_tap2_delay_ms**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_tap2_delay_ms**\ (\ )

Second tap delay time in milliseconds, compared to the original audio. Value can range from 0 to 1500.


----





- |void| **set_tap2_level_db**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_tap2_level_db**\ (\ )

Gain for the second tap, in dB. Value can range from -60 to 0.


----





- |void| **set_tap2_pan**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_tap2_pan**\ (\ )

Pan position for the second tap. Negative values pan the sound to the left, positive pan to the right. Value can range from -1 to 1.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [AudioEffect](class_audioeffect.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AudioEffectReverb](class_audioeffectreverb.md) · [float](class_float.md) · [bool](class_bool.md) · [Audio buses](../tutorials/audio/audio_buses.md) · [Audio effects](../tutorials/audio/audio_effects.md)
