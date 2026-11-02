---
title: "Godot 4.7 - AudioStreamPlayback"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audiostreamplayback.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audiostreamplayback.rst) · [Unmodified local source](../../Source%20Files/classes/class_audiostreamplayback.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioStreamPlayback


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [AudioStreamPlaybackInteractive](https://docs.godotengine.org/en/4.7/classes/class_audiostreamplaybackinteractive.html), [AudioStreamPlaybackPlaylist](https://docs.godotengine.org/en/4.7/classes/class_audiostreamplaybackplaylist.html), [AudioStreamPlaybackPolyphonic](class_audiostreamplaybackpolyphonic.md), [AudioStreamPlaybackResampled](https://docs.godotengine.org/en/4.7/classes/class_audiostreamplaybackresampled.html), [AudioStreamPlaybackSynchronized](https://docs.godotengine.org/en/4.7/classes/class_audiostreamplaybacksynchronized.html)

Meta class for playing back audio.



## Description


Can play, loop, pause a scroll through audio. See [AudioStream](class_audiostream.md) and [AudioStreamOggVorbis](class_audiostreamoggvorbis.md) for usage.



## Tutorials


- [Audio Generator Demo](https://godotengine.org/asset-library/asset/2759)



## Methods




```text
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                 | :ref:`_get_loop_count<class_AudioStreamPlayback_private_method__get_loop_count>`\ (\ ) |virtual| |const|                                                                                |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`                         | :ref:`_get_parameter<class_AudioStreamPlayback_private_method__get_parameter>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |virtual| |const|                                      |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                             | :ref:`_get_playback_position<class_AudioStreamPlayback_private_method__get_playback_position>`\ (\ ) |virtual| |required| |const|                                                       |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                               | :ref:`_is_playing<class_AudioStreamPlayback_private_method__is_playing>`\ (\ ) |virtual| |required| |const|                                                                             |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                 | :ref:`_mix<class_AudioStreamPlayback_private_method__mix>`\ (\ buffer\: ``AudioFrame*``, rate_scale\: :ref:`float<class_float>`, frames\: :ref:`int<class_int>`\ ) |virtual| |required| |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`_seek<class_AudioStreamPlayback_private_method__seek>`\ (\ position\: :ref:`float<class_float>`\ ) |virtual|                                                                      |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`_set_parameter<class_AudioStreamPlayback_private_method__set_parameter>`\ (\ name\: :ref:`StringName<class_StringName>`, value\: :ref:`Variant<class_Variant>`\ ) |virtual|       |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`_start<class_AudioStreamPlayback_private_method__start>`\ (\ from_pos\: :ref:`float<class_float>`\ ) |virtual| |required|                                                         |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`_stop<class_AudioStreamPlayback_private_method__stop>`\ (\ ) |virtual| |required|                                                                                                 |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`_tag_used_streams<class_AudioStreamPlayback_private_method__tag_used_streams>`\ (\ ) |virtual|                                                                                    |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                 | :ref:`get_loop_count<class_AudioStreamPlayback_method_get_loop_count>`\ (\ ) |const|                                                                                                    |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                             | :ref:`get_playback_position<class_AudioStreamPlayback_method_get_playback_position>`\ (\ ) |const|                                                                                      |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AudioSamplePlayback<class_AudioSamplePlayback>` | :ref:`get_sample_playback<class_AudioStreamPlayback_method_get_sample_playback>`\ (\ ) |const|                                                                                          |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                               | :ref:`is_playing<class_AudioStreamPlayback_method_is_playing>`\ (\ ) |const|                                                                                                            |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedVector2Array<class_PackedVector2Array>`   | :ref:`mix_audio<class_AudioStreamPlayback_method_mix_audio>`\ (\ rate_scale\: :ref:`float<class_float>`, frames\: :ref:`int<class_int>`\ )                                              |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`seek<class_AudioStreamPlayback_method_seek>`\ (\ time\: :ref:`float<class_float>` = 0.0\ )                                                                                        |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_sample_playback<class_AudioStreamPlayback_method_set_sample_playback>`\ (\ playback_sample\: :ref:`AudioSamplePlayback<class_AudioSamplePlayback>`\ )                         |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`start<class_AudioStreamPlayback_method_start>`\ (\ from_pos\: :ref:`float<class_float>` = 0.0\ )                                                                                  |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`stop<class_AudioStreamPlayback_method_stop>`\ (\ )                                                                                                                                |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Overridable method. Should return how many times this audio stream has looped. Most built-in playbacks always return `0`.


----




Return the current value of a playback parameter by name (see [AudioStream._get_parameter_list()](class_audiostream.md)).


----




Overridable method. Should return the current progress along the audio stream, in seconds.


----




Overridable method. Should return `true` if this playback is active and playing its audio stream.


----




Override this method to customize how the audio stream is mixed. This method is called even if the playback is not active.

**Note:** It is not useful to override this method in GDScript or C#. Only GDExtension can take advantage of it.


----



|void| **_seek**\ (\ position\: [float](class_float.md)\ ) |virtual| `🔗`

Override this method to customize what happens when seeking this audio stream at the given `position`, such as by calling [AudioStreamPlayer.seek()](class_audiostreamplayer.md).


----



|void| **_set_parameter**\ (\ name\: [StringName](class_stringname.md), value\: [Variant](class_variant.md)\ ) |virtual| `🔗`

Set the current value of a playback parameter by name (see [AudioStream._get_parameter_list()](class_audiostream.md)).


----



|void| **_start**\ (\ from_pos\: [float](class_float.md)\ ) |virtual| |required| `🔗`

Override this method to customize what happens when the playback starts at the given position, such as by calling [AudioStreamPlayer.play()](class_audiostreamplayer.md).


----



|void| **_stop**\ (\ ) |virtual| |required| `🔗`

Override this method to customize what happens when the playback is stopped, such as by calling [AudioStreamPlayer.stop()](class_audiostreamplayer.md).


----



|void| **_tag_used_streams**\ (\ ) |virtual| `🔗`

Overridable method. Called whenever the audio stream is mixed if the playback is active and [AudioServer.set_enable_tagging_used_audio_streams()](class_audioserver.md) has been set to `true`. Editor plugins may use this method to "tag" the current position along the audio stream and display it in a preview.


----




Returns the number of times the stream has looped.


----




Returns the current position in the stream, in seconds.


----




**Experimental:** This method may be changed or removed in future versions.

Returns the [AudioSamplePlayback](https://docs.godotengine.org/en/4.7/classes/class_audiosampleplayback.html) associated with this **AudioStreamPlayback** for playing back the audio sample of this stream.


----




Returns `true` if the stream is playing.


----




Mixes up to `frames` of audio from the stream from the current position, at a rate of `rate_scale`, advancing the stream.

Returns a [PackedVector2Array](class_packedvector2array.md) where each element holds the left and right channel volume levels of each frame.

**Note:** Can return fewer frames than requested, make sure to use the size of the return value.


----



|void| **seek**\ (\ time\: [float](class_float.md) = 0.0\ ) `🔗`

Seeks the stream at the given `time`, in seconds.


----



|void| **set_sample_playback**\ (\ playback_sample\: [AudioSamplePlayback](https://docs.godotengine.org/en/4.7/classes/class_audiosampleplayback.html)\ ) `🔗`

**Experimental:** This method may be changed or removed in future versions.

Associates [AudioSamplePlayback](https://docs.godotengine.org/en/4.7/classes/class_audiosampleplayback.html) to this **AudioStreamPlayback** for playing back the audio sample of this stream.


----



|void| **start**\ (\ from_pos\: [float](class_float.md) = 0.0\ ) `🔗`

Starts the stream from the given `from_pos`, in seconds.


----



|void| **stop**\ (\ ) `🔗`

Stops the stream.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AudioStreamPlaybackPolyphonic](class_audiostreamplaybackpolyphonic.md) · [AudioStream](class_audiostream.md) · [AudioStreamOggVorbis](class_audiostreamoggvorbis.md) · [int](class_int.md) · [Variant](class_variant.md) · [StringName](class_stringname.md) · [float](class_float.md) · [bool](class_bool.md) · [PackedVector2Array](class_packedvector2array.md) · [AudioStreamPlayer](class_audiostreamplayer.md) · [AudioServer](class_audioserver.md)
