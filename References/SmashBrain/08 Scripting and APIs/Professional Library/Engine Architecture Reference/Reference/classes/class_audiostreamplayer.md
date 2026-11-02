---
title: "Godot 4.7 - AudioStreamPlayer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audiostreamplayer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audiostreamplayer.rst) · [Unmodified local source](../../Source%20Files/classes/class_audiostreamplayer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioStreamPlayer


**Inherits:** [Node](class_node.md) **<** [Object](class_object.md)

A node for audio playback.



## Description


The **AudioStreamPlayer** node plays an audio stream non-positionally. It is ideal for user interfaces, menus, or background music.

To use this node, `stream` needs to be set to a valid [AudioStream](class_audiostream.md) resource. Playing more than one sound at the same time is also supported, see `max_polyphony`.

If you need to play audio at a specific position, use [AudioStreamPlayer2D](class_audiostreamplayer2d.md) or [AudioStreamPlayer3D](class_audiostreamplayer3d.md) instead.



## Tutorials


- [Audio streams](../tutorials/audio/audio_streams.md)

- [2D Dodge The Creeps Demo](https://godotengine.org/asset-library/asset/2712)

- [Audio Device Changer Demo](https://godotengine.org/asset-library/asset/2758)

- [Audio Generator Demo](https://godotengine.org/asset-library/asset/2759)

- [Audio Microphone Record Demo](https://godotengine.org/asset-library/asset/2760)

- [Audio Spectrum Visualizer Demo](https://godotengine.org/asset-library/asset/2762)



## Properties




```text
+----------------------------------------------------+----------------------------------------------------------------------+---------------+
| :ref:`bool<class_bool>`                            | :ref:`autoplay<class_AudioStreamPlayer_property_autoplay>`           | ``false``     |
+----------------------------------------------------+----------------------------------------------------------------------+---------------+
| :ref:`StringName<class_StringName>`                | :ref:`bus<class_AudioStreamPlayer_property_bus>`                     | ``&"Master"`` |
+----------------------------------------------------+----------------------------------------------------------------------+---------------+
| :ref:`int<class_int>`                              | :ref:`max_polyphony<class_AudioStreamPlayer_property_max_polyphony>` | ``1``         |
+----------------------------------------------------+----------------------------------------------------------------------+---------------+
| :ref:`MixTarget<enum_AudioStreamPlayer_MixTarget>` | :ref:`mix_target<class_AudioStreamPlayer_property_mix_target>`       | ``0``         |
+----------------------------------------------------+----------------------------------------------------------------------+---------------+
| :ref:`float<class_float>`                          | :ref:`pitch_scale<class_AudioStreamPlayer_property_pitch_scale>`     | ``1.0``       |
+----------------------------------------------------+----------------------------------------------------------------------+---------------+
| :ref:`PlaybackType<enum_AudioServer_PlaybackType>` | :ref:`playback_type<class_AudioStreamPlayer_property_playback_type>` | ``0``         |
+----------------------------------------------------+----------------------------------------------------------------------+---------------+
| :ref:`bool<class_bool>`                            | :ref:`playing<class_AudioStreamPlayer_property_playing>`             | ``false``     |
+----------------------------------------------------+----------------------------------------------------------------------+---------------+
| :ref:`AudioStream<class_AudioStream>`              | :ref:`stream<class_AudioStreamPlayer_property_stream>`               |               |
+----------------------------------------------------+----------------------------------------------------------------------+---------------+
| :ref:`bool<class_bool>`                            | :ref:`stream_paused<class_AudioStreamPlayer_property_stream_paused>` | ``false``     |
+----------------------------------------------------+----------------------------------------------------------------------+---------------+
| :ref:`float<class_float>`                          | :ref:`volume_db<class_AudioStreamPlayer_property_volume_db>`         | ``0.0``       |
+----------------------------------------------------+----------------------------------------------------------------------+---------------+
| :ref:`float<class_float>`                          | :ref:`volume_linear<class_AudioStreamPlayer_property_volume_linear>` |               |
+----------------------------------------------------+----------------------------------------------------------------------+---------------+
```




## Methods




```text
+-------------------------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                             | :ref:`get_playback_position<class_AudioStreamPlayer_method_get_playback_position>`\ (\ )                |
+-------------------------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`AudioStreamPlayback<class_AudioStreamPlayback>` | :ref:`get_stream_playback<class_AudioStreamPlayer_method_get_stream_playback>`\ (\ )                    |
+-------------------------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                               | :ref:`has_stream_playback<class_AudioStreamPlayer_method_has_stream_playback>`\ (\ )                    |
+-------------------------------------------------------+---------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`play<class_AudioStreamPlayer_method_play>`\ (\ from_position\: :ref:`float<class_float>` = 0.0\ ) |
+-------------------------------------------------------+---------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`seek<class_AudioStreamPlayer_method_seek>`\ (\ to_position\: :ref:`float<class_float>`\ )         |
+-------------------------------------------------------+---------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`stop<class_AudioStreamPlayer_method_stop>`\ (\ )                                                  |
+-------------------------------------------------------+---------------------------------------------------------------------------------------------------------+
```



----



## Signals




**finished**\ (\ ) `🔗`

Emitted when a sound finishes playing without interruptions. This signal is *not* emitted when calling `stop()`, or when exiting the tree while sounds are playing.


----



## Enumerations




enum **MixTarget**: `🔗`




The audio will be played only on the first channel. This is the default.




The audio will be played on all surround channels.




The audio will be played on the second channel, which is usually the center.


----



## Property Descriptions






- |void| **set_autoplay**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_autoplay_enabled**\ (\ )

If `true`, this node calls `play()` when entering the tree.


----





- |void| **set_bus**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_bus**\ (\ )

The target bus name. All sounds from this node will be playing on this bus.

**Note:** At runtime, if no bus with the given name exists, all sounds will fall back on `"Master"`. See also [AudioServer.get_bus_name()](class_audioserver.md).


----





- |void| **set_max_polyphony**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_max_polyphony**\ (\ )

The maximum number of sounds this node can play at the same time. Calling `play()` after this value is reached will cut off the oldest sounds.


----





- |void| **set_mix_target**\ (\ value\: `MixTarget`\ )
- `MixTarget` **get_mix_target**\ (\ )

The mix target channels. Has no effect when two speakers or less are detected (see [SpeakerMode](class_audioserver.md)).


----





- |void| **set_pitch_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_pitch_scale**\ (\ )

The audio's pitch and tempo, as a multiplier of the `stream`'s sample rate. A value of `2.0` doubles the audio's pitch, while a value of `0.5` halves the pitch.


----





- |void| **set_playback_type**\ (\ value\: [PlaybackType](class_audioserver.md)\ )
- [PlaybackType](class_audioserver.md) **get_playback_type**\ (\ )

**Experimental:** This property may be changed or removed in future versions.

The playback type of the stream player. If set other than to the default value, it will force that playback type.


----





- |void| **set_playing**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_playing**\ (\ )

If `true`, this node is playing sounds. Setting this property has the same effect as `play()` and `stop()`.


----





- |void| **set_stream**\ (\ value\: [AudioStream](class_audiostream.md)\ )
- [AudioStream](class_audiostream.md) **get_stream**\ (\ )

The [AudioStream](class_audiostream.md) resource to be played. Setting this property stops all currently playing sounds. If left empty, the **AudioStreamPlayer** does not work.


----





- |void| **set_stream_paused**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_stream_paused**\ (\ )

If `true`, the sounds are paused. Setting `stream_paused` to `false` resumes all sounds.

**Note:** This property is automatically changed when exiting or entering the tree, or this node is paused (see [Node.process_mode](class_node.md)).


----





- |void| **set_volume_db**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_volume_db**\ (\ )

Volume of sound, in decibels. This is an offset of the `stream`'s volume.

**Note:** To convert between decibel and linear energy (like most volume sliders do), use `volume_linear`, or [@GlobalScope.db_to_linear()](class_@globalscope.md) and [@GlobalScope.linear_to_db()](class_@globalscope.md).


----





- |void| **set_volume_linear**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_volume_linear**\ (\ )

Volume of sound, as a linear value.

**Note:** This member modifies `volume_db` for convenience. The returned value is equivalent to the result of [@GlobalScope.db_to_linear()](class_@globalscope.md) on `volume_db`. Setting this member is equivalent to setting `volume_db` to the result of [@GlobalScope.linear_to_db()](class_@globalscope.md) on a value.


----



## Method Descriptions





Returns the position in the [AudioStream](class_audiostream.md) of the latest sound, in seconds. Returns `0.0` if no sounds are playing.

**Note:** The position is not always accurate, as the [AudioServer](class_audioserver.md) does not mix audio every processed frame. To get more accurate results, add [AudioServer.get_time_since_last_mix()](class_audioserver.md) to the returned position.

**Note:** This method always returns `0.0` if the `stream` is an [AudioStreamInteractive](class_audiostreaminteractive.md), since it can have multiple clips playing at once.


----




Returns the latest [AudioStreamPlayback](class_audiostreamplayback.md) of this node, usually the most recently created by `play()`. If no sounds are playing, this method fails and returns an empty playback.


----




Returns `true` if any sound is active, even if `stream_paused` is set to `true`. See also `playing` and `get_stream_playback()`.


----



|void| **play**\ (\ from_position\: [float](class_float.md) = 0.0\ ) `🔗`

Plays a sound from the beginning, or the given `from_position` in seconds.


----



|void| **seek**\ (\ to_position\: [float](class_float.md)\ ) `🔗`

Restarts all sounds to be played from the given `to_position`, in seconds. Does nothing if no sounds are playing.


----



|void| **stop**\ (\ ) `🔗`

Stops all sounds from this node.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [Node](class_node.md) · [Object](class_object.md) · [AudioStream](class_audiostream.md) · [AudioStreamPlayer2D](class_audiostreamplayer2d.md) · [AudioStreamPlayer3D](class_audiostreamplayer3d.md) · [bool](class_bool.md) · [StringName](class_stringname.md) · [int](class_int.md) · [float](class_float.md) · [AudioServer](class_audioserver.md) · [AudioStreamPlayback](class_audiostreamplayback.md) · [@GlobalScope](class_@globalscope.md) · [AudioStreamInteractive](class_audiostreaminteractive.md) · [Audio streams](../tutorials/audio/audio_streams.md)
