---
title: "Godot 4.7 - VideoStreamPlayer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_videostreamplayer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_videostreamplayer.rst) · [Unmodified local source](../../Source%20Files/classes/class_videostreamplayer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VideoStreamPlayer


**Inherits:** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A control used for video playback.



## Description


A control used for playback of [VideoStream](https://docs.godotengine.org/en/4.7/classes/class_videostream.html) resources.

Supported video formats are [Ogg Theora](https://www.theora.org/) (`.ogv`, [VideoStreamTheora](https://docs.godotengine.org/en/4.7/classes/class_videostreamtheora.html)) and any format exposed via a GDExtension plugin.

**Warning:** On Web, video playback *will* perform poorly due to missing architecture-specific assembly optimizations.



## Tutorials


- [Playing videos](../tutorials/animation/playing_videos.md)



## Properties




```text
+---------------------------------------+--------------------------------------------------------------------------+---------------+
| :ref:`int<class_int>`                 | :ref:`audio_track<class_VideoStreamPlayer_property_audio_track>`         | ``0``         |
+---------------------------------------+--------------------------------------------------------------------------+---------------+
| :ref:`bool<class_bool>`               | :ref:`autoplay<class_VideoStreamPlayer_property_autoplay>`               | ``false``     |
+---------------------------------------+--------------------------------------------------------------------------+---------------+
| :ref:`int<class_int>`                 | :ref:`buffering_msec<class_VideoStreamPlayer_property_buffering_msec>`   | ``500``       |
+---------------------------------------+--------------------------------------------------------------------------+---------------+
| :ref:`StringName<class_StringName>`   | :ref:`bus<class_VideoStreamPlayer_property_bus>`                         | ``&"Master"`` |
+---------------------------------------+--------------------------------------------------------------------------+---------------+
| :ref:`bool<class_bool>`               | :ref:`expand<class_VideoStreamPlayer_property_expand>`                   | ``false``     |
+---------------------------------------+--------------------------------------------------------------------------+---------------+
| :ref:`bool<class_bool>`               | :ref:`loop<class_VideoStreamPlayer_property_loop>`                       | ``false``     |
+---------------------------------------+--------------------------------------------------------------------------+---------------+
| :ref:`bool<class_bool>`               | :ref:`paused<class_VideoStreamPlayer_property_paused>`                   | ``false``     |
+---------------------------------------+--------------------------------------------------------------------------+---------------+
| :ref:`float<class_float>`             | :ref:`speed_scale<class_VideoStreamPlayer_property_speed_scale>`         | ``1.0``       |
+---------------------------------------+--------------------------------------------------------------------------+---------------+
| :ref:`VideoStream<class_VideoStream>` | :ref:`stream<class_VideoStreamPlayer_property_stream>`                   |               |
+---------------------------------------+--------------------------------------------------------------------------+---------------+
| :ref:`float<class_float>`             | :ref:`stream_position<class_VideoStreamPlayer_property_stream_position>` |               |
+---------------------------------------+--------------------------------------------------------------------------+---------------+
| :ref:`float<class_float>`             | :ref:`volume<class_VideoStreamPlayer_property_volume>`                   |               |
+---------------------------------------+--------------------------------------------------------------------------+---------------+
| :ref:`float<class_float>`             | :ref:`volume_db<class_VideoStreamPlayer_property_volume_db>`             | ``0.0``       |
+---------------------------------------+--------------------------------------------------------------------------+---------------+
```




## Methods




```text
+-----------------------------------+------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`         | :ref:`get_stream_length<class_VideoStreamPlayer_method_get_stream_length>`\ (\ ) |const| |
+-----------------------------------+------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`       | :ref:`get_stream_name<class_VideoStreamPlayer_method_get_stream_name>`\ (\ ) |const|     |
+-----------------------------------+------------------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`get_video_texture<class_VideoStreamPlayer_method_get_video_texture>`\ (\ ) |const| |
+-----------------------------------+------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`           | :ref:`is_playing<class_VideoStreamPlayer_method_is_playing>`\ (\ ) |const|               |
+-----------------------------------+------------------------------------------------------------------------------------------+
| |void|                            | :ref:`play<class_VideoStreamPlayer_method_play>`\ (\ )                                   |
+-----------------------------------+------------------------------------------------------------------------------------------+
| |void|                            | :ref:`stop<class_VideoStreamPlayer_method_stop>`\ (\ )                                   |
+-----------------------------------+------------------------------------------------------------------------------------------+
```



----



## Signals




**finished**\ (\ ) `🔗`

Emitted when playback is finished.


----



## Property Descriptions






- |void| **set_audio_track**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_audio_track**\ (\ )

The embedded audio track to play.


----





- |void| **set_autoplay**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **has_autoplay**\ (\ )

If `true`, playback starts when the scene loads.


----





- |void| **set_buffering_msec**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_buffering_msec**\ (\ )

Amount of time in milliseconds to store in buffer while playing.


----





- |void| **set_bus**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_bus**\ (\ )

Audio bus to use for sound playback.


----





- |void| **set_expand**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **has_expand**\ (\ )

If `true`, the video scales to the control size. Otherwise, the control minimum size will be automatically adjusted to match the video stream's dimensions.


----





- |void| **set_loop**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **has_loop**\ (\ )

If `true`, the video restarts when it reaches its end.


----





- |void| **set_paused**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_paused**\ (\ )

If `true`, the video is paused.


----





- |void| **set_speed_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_speed_scale**\ (\ )

The stream's current speed scale. `1.0` is the normal speed, while `2.0` is double speed and `0.5` is half speed. A speed scale of `0.0` pauses the video, similar to setting `paused` to `true`.


----





- |void| **set_stream**\ (\ value\: [VideoStream](https://docs.godotengine.org/en/4.7/classes/class_videostream.html)\ )
- [VideoStream](https://docs.godotengine.org/en/4.7/classes/class_videostream.html) **get_stream**\ (\ )

The assigned video stream. See description for supported formats.


----





- |void| **set_stream_position**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_stream_position**\ (\ )

The current position of the stream, in seconds.


----





- |void| **set_volume**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_volume**\ (\ )

Audio volume as a linear value.


----





- |void| **set_volume_db**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_volume_db**\ (\ )

Audio volume in dB.


----



## Method Descriptions





The length of the current stream, in seconds.


----




Returns the video stream's name, or `"<No Stream>"` if no video stream is assigned.


----




Returns the current frame as a [Texture2D](class_texture2d.md).


----




Returns `true` if the video is playing.

**Note:** The video is still considered playing if paused during playback.


----



|void| **play**\ (\ ) `🔗`

Starts the video playback from the beginning. If the video is paused, this will not unpause the video.


----



|void| **stop**\ (\ ) `🔗`

Stops the video playback and sets the stream position to 0.

**Note:** Although the stream position will be set to 0, the first frame of the video stream won't become the current frame.

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [int](class_int.md) · [bool](class_bool.md) · [StringName](class_stringname.md) · [float](class_float.md) · [String](class_string.md) · [Texture2D](class_texture2d.md) · [Playing videos](../tutorials/animation/playing_videos.md)
