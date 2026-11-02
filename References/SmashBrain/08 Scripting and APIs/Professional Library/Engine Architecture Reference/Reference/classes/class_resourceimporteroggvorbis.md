---
title: "Godot 4.7 - ResourceImporterOggVorbis"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_resourceimporteroggvorbis.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_resourceimporteroggvorbis.rst) · [Unmodified local source](../../Source%20Files/classes/class_resourceimporteroggvorbis.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ResourceImporterOggVorbis


**Inherits:** [ResourceImporter](class_resourceimporter.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Imports an Ogg Vorbis audio file for playback.



## Description


Ogg Vorbis is a lossy audio format, with better audio quality compared to [ResourceImporterMP3](class_resourceimportermp3.md) at a given bitrate.

In most cases, it's recommended to use Ogg Vorbis over MP3. However, if you're using an MP3 sound source with no higher quality source available, then it's recommended to use the MP3 file directly to avoid double lossy compression.

Ogg Vorbis requires more CPU to decode than [ResourceImporterWAV](class_resourceimporterwav.md). If you need to play a lot of simultaneous sounds, it's recommended to use WAV for those sounds instead, especially if targeting low-end devices.



## Tutorials


- [Importing audio samples](../tutorials/assets_pipeline/importing_audio_samples.md)



## Properties




```text
+---------------------------+--------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`     | :ref:`bar_beats<class_ResourceImporterOggVorbis_property_bar_beats>`     | ``4``     |
+---------------------------+--------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`     | :ref:`beat_count<class_ResourceImporterOggVorbis_property_beat_count>`   | ``0``     |
+---------------------------+--------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`bpm<class_ResourceImporterOggVorbis_property_bpm>`                 | ``0``     |
+---------------------------+--------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`loop<class_ResourceImporterOggVorbis_property_loop>`               | ``false`` |
+---------------------------+--------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`loop_offset<class_ResourceImporterOggVorbis_property_loop_offset>` | ``0``     |
+---------------------------+--------------------------------------------------------------------------+-----------+
```




## Methods




```text
+---------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AudioStreamOggVorbis<class_AudioStreamOggVorbis>` | :ref:`load_from_buffer<class_ResourceImporterOggVorbis_method_load_from_buffer>`\ (\ stream_data\: :ref:`PackedByteArray<class_PackedByteArray>`\ ) |static| |
+---------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AudioStreamOggVorbis<class_AudioStreamOggVorbis>` | :ref:`load_from_file<class_ResourceImporterOggVorbis_method_load_from_file>`\ (\ path\: :ref:`String<class_String>`\ ) |static|                              |
+---------------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions





The number of beats within a single bar in the audio track. This is only relevant for music that wishes to make use of interactive music functionality, not sound effects.

A more convenient editor for `bar_beats` is provided in the **Advanced Import Settings** dialog, as it lets you preview your changes without having to reimport the audio.


----




The length of the audio track, in beats. The actual duration of the audio file might be longer than what is indicated by this property. This is only relevant for music that wishes to make use of interactive music functionality, not sound effects.

A more convenient editor for `beat_count` is provided in the **Advanced Import Settings** dialog, as it lets you preview your changes without having to reimport the audio.


----




The tempo of the audio track, measured in beats per minute. This should match the BPM measure that was used to compose the track. This is only relevant for music that wishes to make use of interactive music functionality, not sound effects.

A more convenient editor for `bpm` is provided in the **Advanced Import Settings** dialog, as it lets you preview your changes without having to reimport the audio.


----




If enabled, the audio will begin playing either from the beginning or from `loop_offset`, after playback ends by either reaching the end of the audio or reaching the end of the last beat according to the amount specified in `beat_count`.

**Note:** In [AudioStreamPlayer](class_audiostreamplayer.md), the [AudioStreamPlayer.finished](class_audiostreamplayer.md) signal won't be emitted for looping audio when it reaches the end of the audio file, as the audio will keep playing indefinitely.


----




Determines where audio will start to loop after playback reaches the end of the audio. This can be used to only loop a part of the audio file, which is useful for some ambient sounds or music. The value is determined in seconds relative to the beginning of the audio. A value of `0.0` will loop the entire audio file.

Only has an effect if `loop` is `true`.

A more convenient editor for `loop_offset` is provided in the **Advanced Import Settings** dialog, as it lets you preview your changes without having to reimport the audio.


----



## Method Descriptions





**Deprecated:** Use [AudioStreamOggVorbis.load_from_buffer()](class_audiostreamoggvorbis.md) instead.

Creates a new [AudioStreamOggVorbis](class_audiostreamoggvorbis.md) instance from the given buffer. The buffer must contain Ogg Vorbis data.


----




**Deprecated:** Use [AudioStreamOggVorbis.load_from_file()](class_audiostreamoggvorbis.md) instead.

Creates a new [AudioStreamOggVorbis](class_audiostreamoggvorbis.md) instance from the given file path. The file must be in Ogg Vorbis format.

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [ResourceImporter](class_resourceimporter.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [ResourceImporterMP3](class_resourceimportermp3.md) · [ResourceImporterWAV](class_resourceimporterwav.md) · [int](class_int.md) · [float](class_float.md) · [bool](class_bool.md) · [AudioStreamOggVorbis](class_audiostreamoggvorbis.md) · [PackedByteArray](class_packedbytearray.md) · [String](class_string.md) · [AudioStreamPlayer](class_audiostreamplayer.md) · [Importing audio samples](../tutorials/assets_pipeline/importing_audio_samples.md)
