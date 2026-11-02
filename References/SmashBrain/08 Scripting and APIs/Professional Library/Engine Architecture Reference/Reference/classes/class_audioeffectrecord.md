---
title: "Godot 4.7 - AudioEffectRecord"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audioeffectrecord.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audioeffectrecord.rst) · [Unmodified local source](../../Source%20Files/classes/class_audioeffectrecord.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioEffectRecord


**Inherits:** [AudioEffect](class_audioeffect.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Audio effect used for recording the sound from an audio bus.



## Description


Allows the user to record the sound from an audio bus into an [AudioStreamWAV](class_audiostreamwav.md). When used on the Master audio bus, this includes all audio output by Godot.

Unlike [AudioEffectCapture](class_audioeffectcapture.md), this effect encodes the recording with the given format (8-bit, 16-bit, or compressed) instead of giving access to the raw audio samples.

Can be used (with an [AudioStreamMicrophone](https://docs.godotengine.org/en/4.7/classes/class_audiostreammicrophone.html)) to record from a microphone.

**Note:** [ProjectSettings.audio/driver/enable_input](class_projectsettings.md) must be `true` for audio input to work. See also that setting's description for caveats related to permissions and operating system privacy settings.



## Tutorials


- [Recording with microphone](../tutorials/audio/recording_with_microphone.md)

- [Audio Microphone Record Demo](https://godotengine.org/asset-library/asset/2760)



## Properties




```text
+-------------------------------------------+--------------------------------------------------------+-------+
| :ref:`Format<enum_AudioStreamWAV_Format>` | :ref:`format<class_AudioEffectRecord_property_format>` | ``1`` |
+-------------------------------------------+--------------------------------------------------------+-------+
```




## Methods




```text
+---------------------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`AudioStreamWAV<class_AudioStreamWAV>` | :ref:`get_recording<class_AudioEffectRecord_method_get_recording>`\ (\ ) |const|                                         |
+---------------------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                     | :ref:`is_recording_active<class_AudioEffectRecord_method_is_recording_active>`\ (\ ) |const|                             |
+---------------------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| |void|                                      | :ref:`set_recording_active<class_AudioEffectRecord_method_set_recording_active>`\ (\ record\: :ref:`bool<class_bool>`\ ) |
+---------------------------------------------+--------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_format**\ (\ value\: [Format](class_audiostreamwav.md)\ )
- [Format](class_audiostreamwav.md) **get_format**\ (\ )

Specifies the format in which the sample will be recorded.


----



## Method Descriptions





Returns the recorded sample.


----




Returns whether the recording is active or not.


----



|void| **set_recording_active**\ (\ record\: [bool](class_bool.md)\ ) `🔗`

If `true`, the sound will be recorded. Note that restarting the recording will remove the previously recorded sample.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [AudioEffect](class_audioeffect.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AudioStreamWAV](class_audiostreamwav.md) · [AudioEffectCapture](class_audioeffectcapture.md) · [ProjectSettings](class_projectsettings.md) · [bool](class_bool.md) · [Recording with microphone](../tutorials/audio/recording_with_microphone.md)
