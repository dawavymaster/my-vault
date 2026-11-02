---
title: "Godot 4.7 - AudioEffectEQ"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audioeffecteq.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audioeffecteq.rst) · [Unmodified local source](../../Source%20Files/classes/class_audioeffecteq.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioEffectEQ


**Inherits:** [AudioEffect](class_audioeffect.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [AudioEffectEQ10](https://docs.godotengine.org/en/4.7/classes/class_audioeffecteq10.html), [AudioEffectEQ21](https://docs.godotengine.org/en/4.7/classes/class_audioeffecteq21.html), [AudioEffectEQ6](https://docs.godotengine.org/en/4.7/classes/class_audioeffecteq6.html)

Base class for audio equalizers (EQ). Gives you control over frequencies.

Use it to create a custom equalizer if [AudioEffectEQ6](https://docs.godotengine.org/en/4.7/classes/class_audioeffecteq6.html), [AudioEffectEQ10](https://docs.godotengine.org/en/4.7/classes/class_audioeffecteq10.html), or [AudioEffectEQ21](https://docs.godotengine.org/en/4.7/classes/class_audioeffecteq21.html) don't fit your needs.



## Description


An "equalizer" gives you control over the gain of frequencies in the entire spectrum, by allowing their adjustment through bands. A band is a point in the frequency spectrum, and each band means a division of the spectrum that can be adjusted.

Use equalizers to compensate for existing deficiencies in the audio, make room for other elements, or remove undesirable frequencies. AudioEffectEQs are useful on the Master bus to balance the entire mix or give it more character. They are also useful when a game is run on a mobile device, to adjust the mix to that kind of speakers (it can be disabled when headphones are plugged in).



## Tutorials


- [Audio buses](../tutorials/audio/audio_buses.md)

- [Audio effects](../tutorials/audio/audio_effects.md)



## Methods




```text
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`     | :ref:`get_band_count<class_AudioEffectEQ_method_get_band_count>`\ (\ ) |const|                                                                      |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_band_gain_db<class_AudioEffectEQ_method_get_band_gain_db>`\ (\ band_idx\: :ref:`int<class_int>`\ ) |const|                                |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_band_gain_db<class_AudioEffectEQ_method_set_band_gain_db>`\ (\ band_idx\: :ref:`int<class_int>`, volume_db\: :ref:`float<class_float>`\ ) |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Returns the number of bands of the equalizer.


----




Returns the band's gain at the specified index, in dB.


----



|void| **set_band_gain_db**\ (\ band_idx\: [int](class_int.md), volume_db\: [float](class_float.md)\ ) `🔗`

Sets band's gain at the specified index, in dB.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [AudioEffect](class_audioeffect.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [int](class_int.md) · [float](class_float.md) · [Audio buses](../tutorials/audio/audio_buses.md) · [Audio effects](../tutorials/audio/audio_effects.md)
