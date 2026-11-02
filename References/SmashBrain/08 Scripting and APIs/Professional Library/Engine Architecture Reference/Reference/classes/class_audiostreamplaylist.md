---
title: "Godot 4.7 - AudioStreamPlaylist"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audiostreamplaylist.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audiostreamplaylist.rst) · [Unmodified local source](../../Source%20Files/classes/class_audiostreamplaylist.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioStreamPlaylist


**Inherits:** [AudioStream](class_audiostream.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)




## Description


An audio stream that can play back sub-streams in sequence. Streams can be added to the Playlist with `set_list_stream()`, and shuffled with `shuffle`.



## Tutorials


- [Audio streams](../tutorials/audio/audio_streams.md)



## Properties




```text
+---------------------------+----------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`fade_time<class_AudioStreamPlaylist_property_fade_time>`       | ``0.3``   |
+---------------------------+----------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`loop<class_AudioStreamPlaylist_property_loop>`                 | ``true``  |
+---------------------------+----------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`shuffle<class_AudioStreamPlaylist_property_shuffle>`           | ``false`` |
+---------------------------+----------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`     | :ref:`stream_count<class_AudioStreamPlaylist_property_stream_count>` | ``0``     |
+---------------------------+----------------------------------------------------------------------+-----------+
```




## Methods




```text
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`             | :ref:`get_bpm<class_AudioStreamPlaylist_method_get_bpm>`\ (\ ) |const|                                                                                                     |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AudioStream<class_AudioStream>` | :ref:`get_list_stream<class_AudioStreamPlaylist_method_get_list_stream>`\ (\ stream_index\: :ref:`int<class_int>`\ ) |const|                                               |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`set_list_stream<class_AudioStreamPlaylist_method_set_list_stream>`\ (\ stream_index\: :ref:`int<class_int>`, audio_stream\: :ref:`AudioStream<class_AudioStream>`\ ) |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Constants




**MAX_STREAMS** = `64` `🔗`

Maximum amount of streams supported in the playlist.


----



## Property Descriptions






- |void| **set_fade_time**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_fade_time**\ (\ )

Fade time used when a stream ends, when going to the next one. Streams are expected to have an extra bit of audio after the end to help with fading.


----





- |void| **set_loop**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **has_loop**\ (\ )

If `true`, the playlist will loop, otherwise the playlist will end when the last stream is finished.


----





- |void| **set_shuffle**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_shuffle**\ (\ )

If `true`, the playlist will shuffle each time playback starts and each time it loops.


----





- |void| **set_stream_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_stream_count**\ (\ )

Amount of streams in the playlist.


----



## Method Descriptions





Returns the BPM of the playlist, which can vary depending on the clip being played.


----




Returns the stream at playback position index.


----



|void| **set_list_stream**\ (\ stream_index\: [int](class_int.md), audio_stream\: [AudioStream](class_audiostream.md)\ ) `🔗`

Sets the stream at playback position index.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [AudioStream](class_audiostream.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [float](class_float.md) · [bool](class_bool.md) · [int](class_int.md) · [Audio streams](../tutorials/audio/audio_streams.md)
