---
title: "Godot 4.7 - AudioStreamRandomizer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audiostreamrandomizer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audiostreamrandomizer.rst) · [Unmodified local source](../../Source%20Files/classes/class_audiostreamrandomizer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioStreamRandomizer


**Inherits:** [AudioStream](class_audiostream.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Wraps a pool of audio streams with pitch and volume shifting.



## Description


Picks a random AudioStream from the pool, depending on the playback mode, and applies random pitch shifting and volume shifting during playback.



## Tutorials


- [Audio streams](../tutorials/audio/audio_streams.md)



## Properties




```text
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+---------+
| :ref:`PlaybackMode<enum_AudioStreamRandomizer_PlaybackMode>` | :ref:`playback_mode<class_AudioStreamRandomizer_property_playback_mode>`                     | ``0``   |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+---------+
| :ref:`float<class_float>`                                    | :ref:`random_pitch<class_AudioStreamRandomizer_property_random_pitch>`                       | ``1.0`` |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+---------+
| :ref:`float<class_float>`                                    | :ref:`random_pitch_semitones<class_AudioStreamRandomizer_property_random_pitch_semitones>`   | ``0.0`` |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+---------+
| :ref:`float<class_float>`                                    | :ref:`random_volume_offset_db<class_AudioStreamRandomizer_property_random_volume_offset_db>` | ``0.0`` |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+---------+
| :ref:`AudioStream<class_AudioStream>`                        | :ref:`stream_{index}/stream<class_AudioStreamRandomizer_property_stream_{index}/stream>`     |         |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+---------+
| :ref:`float<class_float>`                                    | :ref:`stream_{index}/weight<class_AudioStreamRandomizer_property_stream_{index}/weight>`     | ``1.0`` |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+---------+
| :ref:`int<class_int>`                                        | :ref:`streams_count<class_AudioStreamRandomizer_property_streams_count>`                     | ``0``   |
+--------------------------------------------------------------+----------------------------------------------------------------------------------------------+---------+
```




## Methods




```text
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`add_stream<class_AudioStreamRandomizer_method_add_stream>`\ (\ index\: :ref:`int<class_int>`, stream\: :ref:`AudioStream<class_AudioStream>`, weight\: :ref:`float<class_float>` = 1.0\ ) |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AudioStream<class_AudioStream>` | :ref:`get_stream<class_AudioStreamRandomizer_method_get_stream>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                   |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`             | :ref:`get_stream_probability_weight<class_AudioStreamRandomizer_method_get_stream_probability_weight>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                             |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`move_stream<class_AudioStreamRandomizer_method_move_stream>`\ (\ index_from\: :ref:`int<class_int>`, index_to\: :ref:`int<class_int>`\ )                                                  |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`remove_stream<class_AudioStreamRandomizer_method_remove_stream>`\ (\ index\: :ref:`int<class_int>`\ )                                                                                     |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`set_stream<class_AudioStreamRandomizer_method_set_stream>`\ (\ index\: :ref:`int<class_int>`, stream\: :ref:`AudioStream<class_AudioStream>`\ )                                           |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`set_stream_probability_weight<class_AudioStreamRandomizer_method_set_stream_probability_weight>`\ (\ index\: :ref:`int<class_int>`, weight\: :ref:`float<class_float>`\ )                 |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **PlaybackMode**: `🔗`




Pick a stream at random according to the probability weights chosen for each stream, but avoid playing the same stream twice in a row whenever possible. If only 1 sound is present in the pool, the same sound will always play, effectively allowing repeats to occur.




Pick a stream at random according to the probability weights chosen for each stream. If only 1 sound is present in the pool, the same sound will always play.




Play streams in the order they appear in the stream pool. If only 1 sound is present in the pool, the same sound will always play.


----



## Property Descriptions






- |void| **set_playback_mode**\ (\ value\: `PlaybackMode`\ )
- `PlaybackMode` **get_playback_mode**\ (\ )

Controls how this AudioStreamRandomizer picks which AudioStream to play next.


----





- |void| **set_random_pitch**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_random_pitch**\ (\ )

The largest possible frequency multiplier of the random pitch variation. Pitch will be randomly chosen within a range of `1.0 / random_pitch` and `random_pitch`. A value of `1.0` means no variation. A value of `2.0` means pitch will be randomized between double and half.

**Note:** Setting this property also sets `random_pitch_semitones`.


----





- |void| **set_random_pitch_semitones**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_random_pitch_semitones**\ (\ )

The largest possible distance, in semitones, of the random pitch variation. A value of `0.0` means no variation.

**Note:** Setting this property also sets `random_pitch`.


----





- |void| **set_random_volume_offset_db**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_random_volume_offset_db**\ (\ )

The intensity of random volume variation. Volume will be increased or decreased by a random value up to `random_volume_offset_db`. A value of `0.0` means no variation. A value of `3.0` means volume will be randomized between `-3.0 dB` and `+3.0 dB`.


----




The [AudioStream](class_audiostream.md) at `index`.

**Note:** `index` is a value in the `0 .. streams_count - 1` range.


----




The probability weight of the [AudioStream](class_audiostream.md) at `index`.

**Note:** `index` is a value in the `0 .. streams_count - 1` range.


----





- |void| **set_streams_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_streams_count**\ (\ )

The number of streams in the stream pool.


----



## Method Descriptions




|void| **add_stream**\ (\ index\: [int](class_int.md), stream\: [AudioStream](class_audiostream.md), weight\: [float](class_float.md) = 1.0\ ) `🔗`

Insert a stream at the specified index. If the index is less than zero, the insertion occurs at the end of the underlying pool.


----




Returns the stream at the specified index.


----




Returns the probability weight associated with the stream at the given index.


----



|void| **move_stream**\ (\ index_from\: [int](class_int.md), index_to\: [int](class_int.md)\ ) `🔗`

Move a stream from one index to another.


----



|void| **remove_stream**\ (\ index\: [int](class_int.md)\ ) `🔗`

Remove the stream at the specified index.


----



|void| **set_stream**\ (\ index\: [int](class_int.md), stream\: [AudioStream](class_audiostream.md)\ ) `🔗`

Set the AudioStream at the specified index.


----



|void| **set_stream_probability_weight**\ (\ index\: [int](class_int.md), weight\: [float](class_float.md)\ ) `🔗`

Set the probability weight of the stream at the specified index. The higher this value, the more likely that the randomizer will choose this stream during random playback modes.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [AudioStream](class_audiostream.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [float](class_float.md) · [int](class_int.md) · [Audio streams](../tutorials/audio/audio_streams.md)
