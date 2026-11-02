---
title: "Godot 4.7 - AudioStreamOggVorbis"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audiostreamoggvorbis.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audiostreamoggvorbis.rst) · [Unmodified local source](../../Source%20Files/classes/class_audiostreamoggvorbis.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioStreamOggVorbis


**Inherits:** [AudioStream](class_audiostream.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A class representing an Ogg Vorbis audio stream.



## Description


The AudioStreamOggVorbis class is a specialized [AudioStream](class_audiostream.md) for handling Ogg Vorbis file formats. It offers functionality for loading and playing back Ogg Vorbis files, as well as managing looping and other playback properties. More info can be found in [ResourceImporterOggVorbis](class_resourceimporteroggvorbis.md).

This class is part of the audio stream system, which also supports WAV files through the [AudioStreamWAV](class_audiostreamwav.md) class, and MP3 files through the [AudioStreamMP3](class_audiostreammp3.md) class.



## Tutorials


- [Audio streams](../tutorials/audio/audio_streams.md)

- [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)



## Properties




```text
+---------------------------------------------------+-----------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                             | :ref:`bar_beats<class_AudioStreamOggVorbis_property_bar_beats>`             | ``4``     |
+---------------------------------------------------+-----------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                             | :ref:`beat_count<class_AudioStreamOggVorbis_property_beat_count>`           | ``0``     |
+---------------------------------------------------+-----------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                         | :ref:`bpm<class_AudioStreamOggVorbis_property_bpm>`                         | ``0.0``   |
+---------------------------------------------------+-----------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                           | :ref:`loop<class_AudioStreamOggVorbis_property_loop>`                       | ``false`` |
+---------------------------------------------------+-----------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                         | :ref:`loop_offset<class_AudioStreamOggVorbis_property_loop_offset>`         | ``0.0``   |
+---------------------------------------------------+-----------------------------------------------------------------------------+-----------+
| :ref:`OggPacketSequence<class_OggPacketSequence>` | :ref:`packet_sequence<class_AudioStreamOggVorbis_property_packet_sequence>` |           |
+---------------------------------------------------+-----------------------------------------------------------------------------+-----------+
| :ref:`Dictionary<class_Dictionary>`               | :ref:`tags<class_AudioStreamOggVorbis_property_tags>`                       | ``{}``    |
+---------------------------------------------------+-----------------------------------------------------------------------------+-----------+
```




## Methods




```text
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AudioStreamOggVorbis<class_AudioStreamOggVorbis>` | :ref:`load_from_buffer<class_AudioStreamOggVorbis_method_load_from_buffer>`\ (\ stream_data\: :ref:`PackedByteArray<class_PackedByteArray>`\ ) |static| |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AudioStreamOggVorbis<class_AudioStreamOggVorbis>` | :ref:`load_from_file<class_AudioStreamOggVorbis_method_load_from_file>`\ (\ path\: :ref:`String<class_String>`\ ) |static|                              |
+---------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_bar_beats**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_bar_beats**\ (\ )

The number of beats within a single bar in the audio track.


----





- |void| **set_beat_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_beat_count**\ (\ )

The length of the audio track, in beats. The actual duration of the audio file might be longer than what is indicated by this property. It defines the end of the audio for looping, [AudioStreamPlaylist](class_audiostreamplaylist.md), and [AudioStreamInteractive](class_audiostreaminteractive.md).


----





- |void| **set_bpm**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_bpm**\ (\ )

The tempo of the audio track, measured in beats per minute.


----





- |void| **set_loop**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **has_loop**\ (\ )

If `true`, the stream will play again from the specified `loop_offset` once it reaches the end of the audio track, or once it reaches the end of the last beat according to the amount specified in `beat_count`. Useful for ambient sounds and background music.


----





- |void| **set_loop_offset**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_loop_offset**\ (\ )

Time in seconds at which the stream starts after being looped.


----





- |void| **set_packet_sequence**\ (\ value\: [OggPacketSequence](https://docs.godotengine.org/en/4.7/classes/class_oggpacketsequence.html)\ )
- [OggPacketSequence](https://docs.godotengine.org/en/4.7/classes/class_oggpacketsequence.html) **get_packet_sequence**\ (\ )

Contains the raw Ogg data for this stream.


----





- |void| **set_tags**\ (\ value\: [Dictionary](class_dictionary.md)\ )
- [Dictionary](class_dictionary.md) **get_tags**\ (\ )

Contains user-defined tags if found in the Ogg Vorbis data.

Commonly used tags include `title`, `artist`, `album`, `tracknumber`, and `date` (`date` does not have a standard date format).

**Note:** No tag is *guaranteed* to be present in every file, so make sure to account for the keys not always existing.


----



## Method Descriptions





Creates a new **AudioStreamOggVorbis** instance from the given buffer. The buffer must contain Ogg Vorbis data.


----




Creates a new **AudioStreamOggVorbis** instance from the given file path. The file must be in Ogg Vorbis format.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [AudioStream](class_audiostream.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [ResourceImporterOggVorbis](class_resourceimporteroggvorbis.md) · [AudioStreamWAV](class_audiostreamwav.md) · [AudioStreamMP3](class_audiostreammp3.md) · [int](class_int.md) · [float](class_float.md) · [bool](class_bool.md) · [Dictionary](class_dictionary.md) · [PackedByteArray](class_packedbytearray.md) · [String](class_string.md) · [AudioStreamPlaylist](class_audiostreamplaylist.md) · [AudioStreamInteractive](class_audiostreaminteractive.md) · [Audio streams](../tutorials/audio/audio_streams.md) · [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)
