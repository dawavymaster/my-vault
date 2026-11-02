---
title: "Godot 4.7 - AudioStreamPlayer2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audiostreamplayer2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audiostreamplayer2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_audiostreamplayer2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioStreamPlayer2D


**Inherits:** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Plays positional sound in 2D space.



## Description


Plays audio that is attenuated with distance to the listener.

By default, audio is heard from the screen center. This can be changed by adding an [AudioListener2D](https://docs.godotengine.org/en/4.7/classes/class_audiolistener2d.html) node to the scene and enabling it by calling [AudioListener2D.make_current()](https://docs.godotengine.org/en/4.7/classes/class_audiolistener2d.html) on it.

See also [AudioStreamPlayer](class_audiostreamplayer.md) to play a sound non-positionally.

**Note:** Hiding an **AudioStreamPlayer2D** node does not disable its audio output. To temporarily disable an **AudioStreamPlayer2D**'s audio output, set `volume_db` to a very low value like `-100` (which isn't audible to human hearing).



## Tutorials


- [Audio streams](../tutorials/audio/audio_streams.md)



## Properties




```text
+----------------------------------------------------+------------------------------------------------------------------------------+---------------+
| :ref:`int<class_int>`                              | :ref:`area_mask<class_AudioStreamPlayer2D_property_area_mask>`               | ``0``         |
+----------------------------------------------------+------------------------------------------------------------------------------+---------------+
| :ref:`float<class_float>`                          | :ref:`attenuation<class_AudioStreamPlayer2D_property_attenuation>`           | ``1.0``       |
+----------------------------------------------------+------------------------------------------------------------------------------+---------------+
| :ref:`bool<class_bool>`                            | :ref:`autoplay<class_AudioStreamPlayer2D_property_autoplay>`                 | ``false``     |
+----------------------------------------------------+------------------------------------------------------------------------------+---------------+
| :ref:`StringName<class_StringName>`                | :ref:`bus<class_AudioStreamPlayer2D_property_bus>`                           | ``&"Master"`` |
+----------------------------------------------------+------------------------------------------------------------------------------+---------------+
| :ref:`float<class_float>`                          | :ref:`max_distance<class_AudioStreamPlayer2D_property_max_distance>`         | ``2000.0``    |
+----------------------------------------------------+------------------------------------------------------------------------------+---------------+
| :ref:`int<class_int>`                              | :ref:`max_polyphony<class_AudioStreamPlayer2D_property_max_polyphony>`       | ``1``         |
+----------------------------------------------------+------------------------------------------------------------------------------+---------------+
| :ref:`float<class_float>`                          | :ref:`panning_strength<class_AudioStreamPlayer2D_property_panning_strength>` | ``1.0``       |
+----------------------------------------------------+------------------------------------------------------------------------------+---------------+
| :ref:`float<class_float>`                          | :ref:`pitch_scale<class_AudioStreamPlayer2D_property_pitch_scale>`           | ``1.0``       |
+----------------------------------------------------+------------------------------------------------------------------------------+---------------+
| :ref:`PlaybackType<enum_AudioServer_PlaybackType>` | :ref:`playback_type<class_AudioStreamPlayer2D_property_playback_type>`       | ``0``         |
+----------------------------------------------------+------------------------------------------------------------------------------+---------------+
| :ref:`bool<class_bool>`                            | :ref:`playing<class_AudioStreamPlayer2D_property_playing>`                   | ``false``     |
+----------------------------------------------------+------------------------------------------------------------------------------+---------------+
| :ref:`AudioStream<class_AudioStream>`              | :ref:`stream<class_AudioStreamPlayer2D_property_stream>`                     |               |
+----------------------------------------------------+------------------------------------------------------------------------------+---------------+
| :ref:`bool<class_bool>`                            | :ref:`stream_paused<class_AudioStreamPlayer2D_property_stream_paused>`       | ``false``     |
+----------------------------------------------------+------------------------------------------------------------------------------+---------------+
| :ref:`float<class_float>`                          | :ref:`volume_db<class_AudioStreamPlayer2D_property_volume_db>`               | ``0.0``       |
+----------------------------------------------------+------------------------------------------------------------------------------+---------------+
| :ref:`float<class_float>`                          | :ref:`volume_linear<class_AudioStreamPlayer2D_property_volume_linear>`       |               |
+----------------------------------------------------+------------------------------------------------------------------------------+---------------+
```




## Methods




```text
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                             | :ref:`get_playback_position<class_AudioStreamPlayer2D_method_get_playback_position>`\ (\ )                |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`AudioStreamPlayback<class_AudioStreamPlayback>` | :ref:`get_stream_playback<class_AudioStreamPlayer2D_method_get_stream_playback>`\ (\ )                    |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                               | :ref:`has_stream_playback<class_AudioStreamPlayer2D_method_has_stream_playback>`\ (\ )                    |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`play<class_AudioStreamPlayer2D_method_play>`\ (\ from_position\: :ref:`float<class_float>` = 0.0\ ) |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`seek<class_AudioStreamPlayer2D_method_seek>`\ (\ to_position\: :ref:`float<class_float>`\ )         |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`stop<class_AudioStreamPlayer2D_method_stop>`\ (\ )                                                  |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+
```



----



## Signals




**finished**\ (\ ) `🔗`

Emitted when the audio stops playing.


----



## Property Descriptions






- |void| **set_area_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_area_mask**\ (\ )

Determines which [Area2D](class_area2d.md) layers affect the sound for reverb and audio bus effects. Areas can be used to redirect [AudioStream](class_audiostream.md)\ s so that they play in a certain audio bus. An example of how you might use this is making a "water" area so that sounds played in the water are redirected through an audio bus to make them sound like they are being played underwater.


----





- |void| **set_attenuation**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_attenuation**\ (\ )

The volume is attenuated over distance with this as an exponent.


----





- |void| **set_autoplay**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_autoplay_enabled**\ (\ )

If `true`, audio plays when added to scene tree.


----





- |void| **set_bus**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_bus**\ (\ )

Bus on which this audio is playing.

**Note:** When setting this property, keep in mind that no validation is performed to see if the given name matches an existing bus. This is because audio bus layouts might be loaded after this property is set. If this given name can't be resolved at runtime, it will fall back to `"Master"`.


----





- |void| **set_max_distance**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_max_distance**\ (\ )

Maximum distance from which audio is still hearable.


----





- |void| **set_max_polyphony**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_max_polyphony**\ (\ )

The maximum number of sounds this node can play at the same time. Playing additional sounds after this value is reached will cut off the oldest sounds.


----





- |void| **set_panning_strength**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_panning_strength**\ (\ )

Scales the panning strength for this node by multiplying the base [ProjectSettings.audio/general/2d_panning_strength](class_projectsettings.md) with this factor. Higher values will pan audio from left to right more dramatically than lower values.


----





- |void| **set_pitch_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_pitch_scale**\ (\ )

The pitch and the tempo of the audio, as a multiplier of the audio sample's sample rate.


----





- |void| **set_playback_type**\ (\ value\: [PlaybackType](class_audioserver.md)\ )
- [PlaybackType](class_audioserver.md) **get_playback_type**\ (\ )

**Experimental:** This property may be changed or removed in future versions.

The playback type of the stream player. If set other than to the default value, it will force that playback type.


----





- |void| **set_playing**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_playing**\ (\ )

If `true`, audio is playing or is queued to be played (see `play()`).


----





- |void| **set_stream**\ (\ value\: [AudioStream](class_audiostream.md)\ )
- [AudioStream](class_audiostream.md) **get_stream**\ (\ )

The [AudioStream](class_audiostream.md) object to be played.


----





- |void| **set_stream_paused**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_stream_paused**\ (\ )

If `true`, the playback is paused. You can resume it by setting `stream_paused` to `false`.


----





- |void| **set_volume_db**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_volume_db**\ (\ )

Base volume before attenuation, in decibels.


----





- |void| **set_volume_linear**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_volume_linear**\ (\ )

Base volume before attenuation, as a linear value.

**Note:** This member modifies `volume_db` for convenience. The returned value is equivalent to the result of [@GlobalScope.db_to_linear()](class_@globalscope.md) on `volume_db`. Setting this member is equivalent to setting `volume_db` to the result of [@GlobalScope.linear_to_db()](class_@globalscope.md) on a value.


----



## Method Descriptions





Returns the position in the [AudioStream](class_audiostream.md).


----




Returns the [AudioStreamPlayback](class_audiostreamplayback.md) object associated with this **AudioStreamPlayer2D**.


----




Returns whether the [AudioStreamPlayer](class_audiostreamplayer.md) can return the [AudioStreamPlayback](class_audiostreamplayback.md) object or not.


----



|void| **play**\ (\ from_position\: [float](class_float.md) = 0.0\ ) `🔗`

Queues the audio to play on the next physics frame, from the given position `from_position`, in seconds.


----



|void| **seek**\ (\ to_position\: [float](class_float.md)\ ) `🔗`

Sets the position from which audio will be played, in seconds.


----



|void| **stop**\ (\ ) `🔗`

Stops the audio.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [AudioStreamPlayer](class_audiostreamplayer.md) · [int](class_int.md) · [float](class_float.md) · [bool](class_bool.md) · [StringName](class_stringname.md) · [AudioServer](class_audioserver.md) · [AudioStream](class_audiostream.md) · [AudioStreamPlayback](class_audiostreamplayback.md) · [Area2D](class_area2d.md) · [ProjectSettings](class_projectsettings.md) · [@GlobalScope](class_@globalscope.md) · [Audio streams](../tutorials/audio/audio_streams.md)
