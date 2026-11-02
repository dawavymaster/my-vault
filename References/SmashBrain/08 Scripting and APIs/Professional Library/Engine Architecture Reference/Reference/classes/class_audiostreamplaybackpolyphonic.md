---
title: "Godot 4.7 - AudioStreamPlaybackPolyphonic"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audiostreamplaybackpolyphonic.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audiostreamplaybackpolyphonic.rst) · [Unmodified local source](../../Source%20Files/classes/class_audiostreamplaybackpolyphonic.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioStreamPlaybackPolyphonic


**Inherits:** [AudioStreamPlayback](class_audiostreamplayback.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Playback instance for [AudioStreamPolyphonic](https://docs.godotengine.org/en/4.7/classes/class_audiostreampolyphonic.html).



## Description


Playback instance for [AudioStreamPolyphonic](https://docs.godotengine.org/en/4.7/classes/class_audiostreampolyphonic.html). After setting the `stream` property of [AudioStreamPlayer](class_audiostreamplayer.md), [AudioStreamPlayer2D](class_audiostreamplayer2d.md), or [AudioStreamPlayer3D](class_audiostreamplayer3d.md), the playback instance can be obtained by calling [AudioStreamPlayer.get_stream_playback()](class_audiostreamplayer.md), [AudioStreamPlayer2D.get_stream_playback()](class_audiostreamplayer2d.md) or [AudioStreamPlayer3D.get_stream_playback()](class_audiostreamplayer3d.md) methods.



## Methods




```text
+-------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`is_stream_playing<class_AudioStreamPlaybackPolyphonic_method_is_stream_playing>`\ (\ stream\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                                                                                                                                   |
+-------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`   | :ref:`play_stream<class_AudioStreamPlaybackPolyphonic_method_play_stream>`\ (\ stream\: :ref:`AudioStream<class_AudioStream>`, from_offset\: :ref:`float<class_float>` = 0, volume_db\: :ref:`float<class_float>` = 0, pitch_scale\: :ref:`float<class_float>` = 1.0, playback_type\: :ref:`PlaybackType<enum_AudioServer_PlaybackType>` = 0, bus\: :ref:`StringName<class_StringName>` = &"Master"\ ) |
+-------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`set_stream_pitch_scale<class_AudioStreamPlaybackPolyphonic_method_set_stream_pitch_scale>`\ (\ stream\: :ref:`int<class_int>`, pitch_scale\: :ref:`float<class_float>`\ )                                                                                                                                                                                                                        |
+-------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`set_stream_volume<class_AudioStreamPlaybackPolyphonic_method_set_stream_volume>`\ (\ stream\: :ref:`int<class_int>`, volume_db\: :ref:`float<class_float>`\ )                                                                                                                                                                                                                                    |
+-------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`stop_stream<class_AudioStreamPlaybackPolyphonic_method_stop_stream>`\ (\ stream\: :ref:`int<class_int>`\ )                                                                                                                                                                                                                                                                                       |
+-------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Constants




**INVALID_ID** = `-1` `🔗`

Returned by `play_stream()` in case it could not allocate a stream for playback.


----



## Method Descriptions





Returns `true` if the stream associated with the given integer ID is still playing. Check `play_stream()` for information on when this ID becomes invalid.


----




Play an [AudioStream](class_audiostream.md) at a given offset, volume, pitch scale, playback type, and bus. Playback starts immediately.

The return value is a unique integer ID that is associated to this playback stream and which can be used to control it.

This ID becomes invalid when the stream ends (if it does not loop), when the **AudioStreamPlaybackPolyphonic** is stopped, or when `stop_stream()` is called.

This function returns `INVALID_ID` if the amount of streams currently playing equals [AudioStreamPolyphonic.polyphony](https://docs.godotengine.org/en/4.7/classes/class_audiostreampolyphonic.html). If you need a higher amount of maximum polyphony, raise this value.


----



|void| **set_stream_pitch_scale**\ (\ stream\: [int](class_int.md), pitch_scale\: [float](class_float.md)\ ) `🔗`

Change the stream pitch scale. The `stream` argument is an integer ID returned by `play_stream()`.


----



|void| **set_stream_volume**\ (\ stream\: [int](class_int.md), volume_db\: [float](class_float.md)\ ) `🔗`

Change the stream volume (in db). The `stream` argument is an integer ID returned by `play_stream()`.


----



|void| **stop_stream**\ (\ stream\: [int](class_int.md)\ ) `🔗`

Stop a stream. The `stream` argument is an integer ID returned by `play_stream()`, which becomes invalid after calling this function.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [AudioStreamPlayback](class_audiostreamplayback.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AudioStreamPlayer](class_audiostreamplayer.md) · [AudioStreamPlayer2D](class_audiostreamplayer2d.md) · [AudioStreamPlayer3D](class_audiostreamplayer3d.md) · [bool](class_bool.md) · [int](class_int.md) · [AudioStream](class_audiostream.md) · [float](class_float.md) · [AudioServer](class_audioserver.md) · [StringName](class_stringname.md)
