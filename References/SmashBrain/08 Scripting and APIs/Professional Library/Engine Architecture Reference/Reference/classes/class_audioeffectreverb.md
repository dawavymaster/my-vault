---
title: "Godot 4.7 - AudioEffectReverb"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audioeffectreverb.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audioeffectreverb.rst) · [Unmodified local source](../../Source%20Files/classes/class_audioeffectreverb.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioEffectReverb


**Inherits:** [AudioEffect](class_audioeffect.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Adds a reverberation audio effect to an audio bus.

Emulates an echo by playing a blurred version of the input audio.



## Description


A "reverb" effect plays the input audio back continuously, decaying over a period of time. It simulates sounds in different kinds of spaces, ranging from small rooms, to big caverns.

See also [AudioEffectDelay](class_audioeffectdelay.md) for a non-blurry type of echo.



## Tutorials


- [Audio buses](../tutorials/audio/audio_buses.md)

- [Audio effects](../tutorials/audio/audio_effects.md)

- [Third Person Shooter (TPS) Demo](https://godotengine.org/asset-library/asset/2710)



## Properties




```text
+---------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`damping<class_AudioEffectReverb_property_damping>`                     | ``0.5``   |
+---------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`dry<class_AudioEffectReverb_property_dry>`                             | ``1.0``   |
+---------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`hipass<class_AudioEffectReverb_property_hipass>`                       | ``0.0``   |
+---------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`predelay_feedback<class_AudioEffectReverb_property_predelay_feedback>` | ``0.4``   |
+---------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`predelay_msec<class_AudioEffectReverb_property_predelay_msec>`         | ``150.0`` |
+---------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`room_size<class_AudioEffectReverb_property_room_size>`                 | ``0.8``   |
+---------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`spread<class_AudioEffectReverb_property_spread>`                       | ``1.0``   |
+---------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`wet<class_AudioEffectReverb_property_wet>`                             | ``0.5``   |
+---------------------------+------------------------------------------------------------------------------+-----------+
```



----



## Property Descriptions






- |void| **set_damping**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_damping**\ (\ )

Defines how reflective the imaginary room's walls are. The more reflective, the more high frequency content the reverb has. Value can range from 0 to 1.


----





- |void| **set_dry**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_dry**\ (\ )

The volume ratio of the original audio. At 0, only the modified audio is outputted. Value can range from 0 to 1.


----





- |void| **set_hpf**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_hpf**\ (\ )

High-pass filter allows frequencies higher than a certain cutoff threshold and attenuates frequencies lower than the cutoff threshold. Value can range from 0 to 1.


----





- |void| **set_predelay_feedback**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_predelay_feedback**\ (\ )

Gain of early reflection copies. At higher values, early reflection copies are louder and ring out for longer. Value can range from 0 to 1.


----





- |void| **set_predelay_msec**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_predelay_msec**\ (\ )

Time between the original audio and the early reflections of the reverb signal, in milliseconds. Value can range from 20 to 500.


----





- |void| **set_room_size**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_room_size**\ (\ )

Dimensions of simulated room. Bigger means more echoes. Value can range from 0 to 1.


----





- |void| **set_spread**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_spread**\ (\ )

Widens or narrows the stereo image of the reverb tail. At 1, it fully widens. Value can range from 0 to 1.


----





- |void| **set_wet**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_wet**\ (\ )

The volume ratio of the modified audio. At 0, only the original audio is outputted. Value can range from 0 to 1.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [AudioEffect](class_audioeffect.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AudioEffectDelay](class_audioeffectdelay.md) · [float](class_float.md) · [Audio buses](../tutorials/audio/audio_buses.md) · [Audio effects](../tutorials/audio/audio_effects.md)
