---
title: "Godot 4.7 - AudioStreamMP3"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audiostreammp3.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audiostreammp3.rst) · [Unmodified local source](../../Source%20Files/classes/class_audiostreammp3.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioStreamMP3


**Inherits:** [AudioStream](class_audiostream.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

MP3 audio stream driver.



## Description


MP3 audio stream driver. See `data` if you want to load an MP3 file at run-time. More info can be found in [ResourceImporterMP3](class_resourceimportermp3.md).

**Note:** This class can optionally support legacy MP1 and MP2 formats, provided that the engine is compiled with the `minimp3_extra_formats=yes` SCons option. These extra formats are not enabled by default.



## Tutorials


- [Audio streams](../tutorials/audio/audio_streams.md)

- [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)



## Properties




```text
+-----------------------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`                         | :ref:`bar_beats<class_AudioStreamMP3_property_bar_beats>`     | ``4``                 |
+-----------------------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`                         | :ref:`beat_count<class_AudioStreamMP3_property_beat_count>`   | ``0``                 |
+-----------------------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                     | :ref:`bpm<class_AudioStreamMP3_property_bpm>`                 | ``0.0``               |
+-----------------------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`PackedByteArray<class_PackedByteArray>` | :ref:`data<class_AudioStreamMP3_property_data>`               | ``PackedByteArray()`` |
+-----------------------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                       | :ref:`loop<class_AudioStreamMP3_property_loop>`               | ``false``             |
+-----------------------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                     | :ref:`loop_offset<class_AudioStreamMP3_property_loop_offset>` | ``0.0``               |
+-----------------------------------------------+---------------------------------------------------------------+-----------------------+
```




## Methods




```text
+---------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AudioStreamMP3<class_AudioStreamMP3>` | :ref:`load_from_buffer<class_AudioStreamMP3_method_load_from_buffer>`\ (\ stream_data\: :ref:`PackedByteArray<class_PackedByteArray>`\ ) |static| |
+---------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AudioStreamMP3<class_AudioStreamMP3>` | :ref:`load_from_file<class_AudioStreamMP3_method_load_from_file>`\ (\ path\: :ref:`String<class_String>`\ ) |static|                              |
+---------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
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





- |void| **set_data**\ (\ value\: [PackedByteArray](class_packedbytearray.md)\ )
- [PackedByteArray](class_packedbytearray.md) **get_data**\ (\ )

Contains the audio data in bytes.

You can load a file without having to import it beforehand using the code snippet below. Keep in mind that this snippet loads the whole file into memory and may not be ideal for huge files (hundreds of megabytes or more).




```gdscript
func load_mp3(path):
    var file = FileAccess.open(path, FileAccess.READ)
    var sound = AudioStreamMP3.new()
    sound.data = file.get_buffer(file.get_length())
    return sound
```


```csharp
public AudioStreamMP3 LoadMP3(string path)
{
    using var file = FileAccess.Open(path, FileAccess.ModeFlags.Read);
    var sound = new AudioStreamMP3();
    sound.Data = file.GetBuffer(file.GetLength());
    return sound;
}
```

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedByteArray](class_packedbytearray.md) for more details.


----





- |void| **set_loop**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **has_loop**\ (\ )

If `true`, the stream will play again from the specified `loop_offset` once it reaches the end of the audio track, or once it reaches the end of the last beat according to the amount specified in `beat_count`. Useful for ambient sounds and background music.


----





- |void| **set_loop_offset**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_loop_offset**\ (\ )

Time in seconds at which the stream starts after being looped.


----



## Method Descriptions





Creates a new **AudioStreamMP3** instance from the given buffer. The buffer must contain MP3 data.


----




Creates a new **AudioStreamMP3** instance from the given file path. The file must be in MP3 format.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [AudioStream](class_audiostream.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [ResourceImporterMP3](class_resourceimportermp3.md) · [int](class_int.md) · [float](class_float.md) · [PackedByteArray](class_packedbytearray.md) · [bool](class_bool.md) · [String](class_string.md) · [AudioStreamPlaylist](class_audiostreamplaylist.md) · [AudioStreamInteractive](class_audiostreaminteractive.md) · [Audio streams](../tutorials/audio/audio_streams.md) · [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)
