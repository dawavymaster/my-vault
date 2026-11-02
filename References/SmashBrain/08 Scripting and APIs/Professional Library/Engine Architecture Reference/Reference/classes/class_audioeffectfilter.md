---
title: "Godot 4.7 - AudioEffectFilter"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audioeffectfilter.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audioeffectfilter.rst) · [Unmodified local source](../../Source%20Files/classes/class_audioeffectfilter.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioEffectFilter


**Inherits:** [AudioEffect](class_audioeffect.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [AudioEffectBandLimitFilter](https://docs.godotengine.org/en/4.7/classes/class_audioeffectbandlimitfilter.html), [AudioEffectBandPassFilter](https://docs.godotengine.org/en/4.7/classes/class_audioeffectbandpassfilter.html), [AudioEffectHighPassFilter](https://docs.godotengine.org/en/4.7/classes/class_audioeffecthighpassfilter.html), [AudioEffectHighShelfFilter](https://docs.godotengine.org/en/4.7/classes/class_audioeffecthighshelffilter.html), [AudioEffectLowPassFilter](https://docs.godotengine.org/en/4.7/classes/class_audioeffectlowpassfilter.html), [AudioEffectLowShelfFilter](https://docs.godotengine.org/en/4.7/classes/class_audioeffectlowshelffilter.html), [AudioEffectNotchFilter](https://docs.godotengine.org/en/4.7/classes/class_audioeffectnotchfilter.html)

Base class for filters. Use effects that inherit this class instead of using it directly.



## Description


A "filter" controls the gain of frequencies, using `cutoff_hz` as a frequency threshold. Filters can help to give room for each sound, and create interesting effects.

There are different types of filter that inherit this class:

Shelf filters: [AudioEffectLowShelfFilter](https://docs.godotengine.org/en/4.7/classes/class_audioeffectlowshelffilter.html) and [AudioEffectHighShelfFilter](https://docs.godotengine.org/en/4.7/classes/class_audioeffecthighshelffilter.html)\ 

Band-pass and notch filters: [AudioEffectBandPassFilter](https://docs.godotengine.org/en/4.7/classes/class_audioeffectbandpassfilter.html), [AudioEffectBandLimitFilter](https://docs.godotengine.org/en/4.7/classes/class_audioeffectbandlimitfilter.html), and [AudioEffectNotchFilter](https://docs.godotengine.org/en/4.7/classes/class_audioeffectnotchfilter.html)\ 

Low/high-pass filters: [AudioEffectLowPassFilter](https://docs.godotengine.org/en/4.7/classes/class_audioeffectlowpassfilter.html) and [AudioEffectHighPassFilter](https://docs.godotengine.org/en/4.7/classes/class_audioeffecthighpassfilter.html)



## Tutorials


- [Audio buses](../tutorials/audio/audio_buses.md)

- [Audio effects](../tutorials/audio/audio_effects.md)



## Properties




```text
+--------------------------------------------------+--------------------------------------------------------------+------------+
| :ref:`float<class_float>`                        | :ref:`cutoff_hz<class_AudioEffectFilter_property_cutoff_hz>` | ``2000.0`` |
+--------------------------------------------------+--------------------------------------------------------------+------------+
| :ref:`FilterDB<enum_AudioEffectFilter_FilterDB>` | :ref:`db<class_AudioEffectFilter_property_db>`               | ``0``      |
+--------------------------------------------------+--------------------------------------------------------------+------------+
| :ref:`float<class_float>`                        | :ref:`gain<class_AudioEffectFilter_property_gain>`           | ``1.0``    |
+--------------------------------------------------+--------------------------------------------------------------+------------+
| :ref:`float<class_float>`                        | :ref:`resonance<class_AudioEffectFilter_property_resonance>` | ``0.5``    |
+--------------------------------------------------+--------------------------------------------------------------+------------+
```



----



## Enumerations




enum **FilterDB**: `🔗`




Cutting off at 6 dB per octave. One octave is twice the frequency above `cutoff_hz`, or half the frequency below `cutoff_hz`.




Cutting off at 12 dB per octave. One octave is twice the frequency above `cutoff_hz`, or half the frequency below `cutoff_hz`.




Cutting off at 18 dB per octave. One octave is twice the frequency above `cutoff_hz`, or half the frequency below `cutoff_hz`.




Cutting off at 24 dB per octave. One octave is twice the frequency above `cutoff_hz`, or half the frequency below `cutoff_hz`.


----



## Property Descriptions






- |void| **set_cutoff**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_cutoff**\ (\ )

Frequency threshold for the filter, in Hz. Value can range from 1 to 20500.


----





- |void| **set_db**\ (\ value\: `FilterDB`\ )
- `FilterDB` **get_db**\ (\ )

Steepness of the cutoff curve in dB per octave (twice the frequency above `cutoff_hz`, or half the frequency below `cutoff_hz`), also known as the "order" of the filter. Higher orders have a more aggressive cutoff.


----





- |void| **set_gain**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_gain**\ (\ )

Gain of the frequencies affected by the filter. This property is only available for [AudioEffectLowShelfFilter](https://docs.godotengine.org/en/4.7/classes/class_audioeffectlowshelffilter.html) and [AudioEffectHighShelfFilter](https://docs.godotengine.org/en/4.7/classes/class_audioeffecthighshelffilter.html). Value can range from 0 to 4.


----





- |void| **set_resonance**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_resonance**\ (\ )

Gain at or directly next to the `cutoff_hz` frequency threshold. Value can range from 0 to 1.

Its exact behavior depends on the selected filter type:

- For shelf filters, it accentuates or masks the order by increasing frequencies right next to the `cutoff_hz` frequency and decreasing frequencies on the opposite side.

- For the band-pass and notch filters, it widens or narrows the filter at the `cutoff_hz` frequency threshold.

- For low/high-pass filters, it increases or decreases frequencies at the `cutoff_hz` frequency threshold.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [AudioEffect](class_audioeffect.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [float](class_float.md) · [Audio buses](../tutorials/audio/audio_buses.md) · [Audio effects](../tutorials/audio/audio_effects.md)
