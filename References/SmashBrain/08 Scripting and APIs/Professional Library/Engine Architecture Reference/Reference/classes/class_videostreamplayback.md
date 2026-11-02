---
title: "Godot 4.7 - VideoStreamPlayback"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_videostreamplayback.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_videostreamplayback.rst) · [Unmodified local source](../../Source%20Files/classes/class_videostreamplayback.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VideoStreamPlayback


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Internal class used by [VideoStream](https://docs.godotengine.org/en/4.7/classes/class_videostream.html) to manage playback state when played from a [VideoStreamPlayer](class_videostreamplayer.md).



## Description


This class is intended to be overridden by video decoder extensions with custom implementations of [VideoStream](https://docs.godotengine.org/en/4.7/classes/class_videostream.html).



## Methods




```text
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`             | :ref:`_get_channels<class_VideoStreamPlayback_private_method__get_channels>`\ (\ ) |virtual| |const|                                                                                                                            |
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`         | :ref:`_get_length<class_VideoStreamPlayback_private_method__get_length>`\ (\ ) |virtual| |const|                                                                                                                                |
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`             | :ref:`_get_mix_rate<class_VideoStreamPlayback_private_method__get_mix_rate>`\ (\ ) |virtual| |const|                                                                                                                            |
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`         | :ref:`_get_playback_position<class_VideoStreamPlayback_private_method__get_playback_position>`\ (\ ) |virtual| |const|                                                                                                          |
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`_get_texture<class_VideoStreamPlayback_private_method__get_texture>`\ (\ ) |virtual| |const|                                                                                                                              |
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`           | :ref:`_is_paused<class_VideoStreamPlayback_private_method__is_paused>`\ (\ ) |virtual| |const|                                                                                                                                  |
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`           | :ref:`_is_playing<class_VideoStreamPlayback_private_method__is_playing>`\ (\ ) |virtual| |const|                                                                                                                                |
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`_play<class_VideoStreamPlayback_private_method__play>`\ (\ ) |virtual|                                                                                                                                                    |
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`_seek<class_VideoStreamPlayback_private_method__seek>`\ (\ time\: :ref:`float<class_float>`\ ) |virtual|                                                                                                                  |
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`_set_audio_track<class_VideoStreamPlayback_private_method__set_audio_track>`\ (\ idx\: :ref:`int<class_int>`\ ) |virtual|                                                                                                 |
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`_set_paused<class_VideoStreamPlayback_private_method__set_paused>`\ (\ paused\: :ref:`bool<class_bool>`\ ) |virtual|                                                                                                      |
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`_stop<class_VideoStreamPlayback_private_method__stop>`\ (\ ) |virtual|                                                                                                                                                    |
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`_update<class_VideoStreamPlayback_private_method__update>`\ (\ delta\: :ref:`float<class_float>`\ ) |virtual| |required|                                                                                                  |
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`             | :ref:`mix_audio<class_VideoStreamPlayback_method_mix_audio>`\ (\ num_frames\: :ref:`int<class_int>`, buffer\: :ref:`PackedFloat32Array<class_PackedFloat32Array>` = PackedFloat32Array(), offset\: :ref:`int<class_int>` = 0\ ) |
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Returns the number of audio channels.


----




Returns the video duration in seconds, if known, or 0 if unknown.


----




Returns the audio sample rate used for mixing.


----




Return the current playback timestamp. Called in response to the [VideoStreamPlayer.stream_position](class_videostreamplayer.md) getter.


----




Allocates a [Texture2D](class_texture2d.md) in which decoded video frames will be drawn.


----




Returns the paused status, as set by `_set_paused()`.


----




Returns the playback state, as determined by calls to `_play()` and `_stop()`.


----



|void| **_play**\ (\ ) |virtual| `🔗`

Called in response to [VideoStreamPlayer.autoplay](class_videostreamplayer.md) or [VideoStreamPlayer.play()](class_videostreamplayer.md). Note that manual playback may also invoke `_stop()` multiple times before this method is called. `_is_playing()` should return `true` once playing.


----



|void| **_seek**\ (\ time\: [float](class_float.md)\ ) |virtual| `🔗`

Seeks to `time` seconds. Called in response to the [VideoStreamPlayer.stream_position](class_videostreamplayer.md) setter.


----



|void| **_set_audio_track**\ (\ idx\: [int](class_int.md)\ ) |virtual| `🔗`

Select the audio track `idx`. Called when playback starts, and in response to the [VideoStreamPlayer.audio_track](class_videostreamplayer.md) setter.


----



|void| **_set_paused**\ (\ paused\: [bool](class_bool.md)\ ) |virtual| `🔗`

Set the paused status of video playback. `_is_paused()` must return `paused`. Called in response to the [VideoStreamPlayer.paused](class_videostreamplayer.md) setter.


----



|void| **_stop**\ (\ ) |virtual| `🔗`

Stops playback. May be called multiple times before `_play()`, or in response to [VideoStreamPlayer.stop()](class_videostreamplayer.md). `_is_playing()` should return `false` once stopped.


----



|void| **_update**\ (\ delta\: [float](class_float.md)\ ) |virtual| |required| `🔗`

Ticks video playback for `delta` seconds. Called every frame as long as both `_is_paused()` and `_is_playing()` return `true`.


----




Render `num_frames` audio frames (of `_get_channels()` floats each) from `buffer`, starting from index `offset` in the array. Returns the number of audio frames rendered, or -1 on error.

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [VideoStreamPlayer](class_videostreamplayer.md) · [int](class_int.md) · [float](class_float.md) · [Texture2D](class_texture2d.md) · [bool](class_bool.md) · [PackedFloat32Array](class_packedfloat32array.md)
