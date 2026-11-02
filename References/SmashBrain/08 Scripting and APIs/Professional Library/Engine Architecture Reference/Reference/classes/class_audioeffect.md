---
title: "Godot 4.7 - AudioEffect"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audioeffect.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audioeffect.rst) · [Unmodified local source](../../Source%20Files/classes/class_audioeffect.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioEffect


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [AudioEffectAmplify](https://docs.godotengine.org/en/4.7/classes/class_audioeffectamplify.html), [AudioEffectCapture](class_audioeffectcapture.md), [AudioEffectChorus](class_audioeffectchorus.md), [AudioEffectCompressor](class_audioeffectcompressor.md), [AudioEffectDelay](class_audioeffectdelay.md), [AudioEffectDistortion](class_audioeffectdistortion.md), [AudioEffectEQ](class_audioeffecteq.md), [AudioEffectFilter](class_audioeffectfilter.md), [AudioEffectHardLimiter](class_audioeffecthardlimiter.md), [AudioEffectLimiter](class_audioeffectlimiter.md), [AudioEffectPanner](https://docs.godotengine.org/en/4.7/classes/class_audioeffectpanner.html), [AudioEffectPhaser](class_audioeffectphaser.md), [AudioEffectPitchShift](class_audioeffectpitchshift.md), [AudioEffectRecord](class_audioeffectrecord.md), [AudioEffectReverb](class_audioeffectreverb.md), [AudioEffectSpectrumAnalyzer](class_audioeffectspectrumanalyzer.md), [AudioEffectStereoEnhance](https://docs.godotengine.org/en/4.7/classes/class_audioeffectstereoenhance.html)

Base class for audio effect resources.



## Description


The base [Resource](class_resource.md) for every audio effect. In the editor, an audio effect can be added to the current bus layout through the Audio panel. At run-time, it is also possible to manipulate audio effects through [AudioServer.add_bus_effect()](class_audioserver.md), [AudioServer.remove_bus_effect()](class_audioserver.md), and [AudioServer.get_bus_effect()](class_audioserver.md).

When applied on a bus, an audio effect creates a corresponding [AudioEffectInstance](https://docs.godotengine.org/en/4.7/classes/class_audioeffectinstance.html). The instance is directly responsible for manipulating sound, based on the original audio effect's properties.



## Tutorials


- [Audio buses](../tutorials/audio/audio_buses.md)

- [Audio effects](../tutorials/audio/audio_effects.md)

- [Audio Microphone Record Demo](https://godotengine.org/asset-library/asset/2760)



## Methods




```text
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------+
| :ref:`AudioEffectInstance<class_AudioEffectInstance>` | :ref:`_instantiate<class_AudioEffect_private_method__instantiate>`\ (\ ) |virtual| |required| |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Override this method to customize the [AudioEffectInstance](https://docs.godotengine.org/en/4.7/classes/class_audioeffectinstance.html) created when this effect is applied on a bus in the editor's Audio panel, or through [AudioServer.add_bus_effect()](class_audioserver.md).


```text
extends AudioEffect

@export var strength = 4.0

func _instantiate():
    var effect = CustomAudioEffectInstance.new()
    effect.base = self

    return effect
```

**Note:** It is recommended to keep a reference to the original **AudioEffect** in the new instance. Depending on the implementation this allows the effect instance to listen for changes at run-time and be modified accordingly.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AudioEffectCapture](class_audioeffectcapture.md) · [AudioEffectChorus](class_audioeffectchorus.md) · [AudioEffectCompressor](class_audioeffectcompressor.md) · [AudioEffectDelay](class_audioeffectdelay.md) · [AudioEffectDistortion](class_audioeffectdistortion.md) · [AudioEffectEQ](class_audioeffecteq.md) · [AudioEffectFilter](class_audioeffectfilter.md) · [AudioEffectHardLimiter](class_audioeffecthardlimiter.md) · [AudioEffectLimiter](class_audioeffectlimiter.md) · [AudioEffectPhaser](class_audioeffectphaser.md) · [AudioEffectPitchShift](class_audioeffectpitchshift.md) · [AudioEffectRecord](class_audioeffectrecord.md) · [AudioEffectReverb](class_audioeffectreverb.md) · [AudioEffectSpectrumAnalyzer](class_audioeffectspectrumanalyzer.md) · [AudioServer](class_audioserver.md) · [Audio buses](../tutorials/audio/audio_buses.md) · [Audio effects](../tutorials/audio/audio_effects.md)
