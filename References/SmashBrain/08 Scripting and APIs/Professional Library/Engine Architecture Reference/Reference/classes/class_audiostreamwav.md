---
title: "Godot 4.7 - AudioStreamWAV"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audiostreamwav.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audiostreamwav.rst) · [Unmodified local source](../../Source%20Files/classes/class_audiostreamwav.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioStreamWAV


**Inherits:** [AudioStream](class_audiostream.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Stores audio data loaded from WAV files.



## Description


AudioStreamWAV stores sound samples loaded from WAV files. To play the stored sound, use an [AudioStreamPlayer](class_audiostreamplayer.md) (for non-positional audio) or [AudioStreamPlayer2D](class_audiostreamplayer2d.md)/[AudioStreamPlayer3D](class_audiostreamplayer3d.md) (for positional audio). The sound can be looped.

This class can also be used to store dynamically-generated PCM audio data. See also [AudioStreamGenerator](class_audiostreamgenerator.md) for procedural audio generation.



## Tutorials


- [Audio streams](../tutorials/audio/audio_streams.md)

- [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)



## Properties




```text
+-----------------------------------------------+-------------------------------------------------------------+-----------------------+
| :ref:`PackedByteArray<class_PackedByteArray>` | :ref:`data<class_AudioStreamWAV_property_data>`             | ``PackedByteArray()`` |
+-----------------------------------------------+-------------------------------------------------------------+-----------------------+
| :ref:`Format<enum_AudioStreamWAV_Format>`     | :ref:`format<class_AudioStreamWAV_property_format>`         | ``0``                 |
+-----------------------------------------------+-------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`                         | :ref:`loop_begin<class_AudioStreamWAV_property_loop_begin>` | ``0``                 |
+-----------------------------------------------+-------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`                         | :ref:`loop_end<class_AudioStreamWAV_property_loop_end>`     | ``0``                 |
+-----------------------------------------------+-------------------------------------------------------------+-----------------------+
| :ref:`LoopMode<enum_AudioStreamWAV_LoopMode>` | :ref:`loop_mode<class_AudioStreamWAV_property_loop_mode>`   | ``0``                 |
+-----------------------------------------------+-------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`                         | :ref:`mix_rate<class_AudioStreamWAV_property_mix_rate>`     | ``44100``             |
+-----------------------------------------------+-------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                       | :ref:`stereo<class_AudioStreamWAV_property_stereo>`         | ``false``             |
+-----------------------------------------------+-------------------------------------------------------------+-----------------------+
| :ref:`Dictionary<class_Dictionary>`           | :ref:`tags<class_AudioStreamWAV_property_tags>`             | ``{}``                |
+-----------------------------------------------+-------------------------------------------------------------+-----------------------+
```




## Methods




```text
+---------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AudioStreamWAV<class_AudioStreamWAV>` | :ref:`load_from_buffer<class_AudioStreamWAV_method_load_from_buffer>`\ (\ stream_data\: :ref:`PackedByteArray<class_PackedByteArray>`, options\: :ref:`Dictionary<class_Dictionary>` = {}\ ) |static| |
+---------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AudioStreamWAV<class_AudioStreamWAV>` | :ref:`load_from_file<class_AudioStreamWAV_method_load_from_file>`\ (\ path\: :ref:`String<class_String>`, options\: :ref:`Dictionary<class_Dictionary>` = {}\ ) |static|                              |
+---------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`       | :ref:`save_to_wav<class_AudioStreamWAV_method_save_to_wav>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                                 |
+---------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **Format**: `🔗`




8-bit PCM audio codec.




16-bit PCM audio codec.




Audio is lossily compressed as IMA ADPCM.




Audio is lossily compressed as [Quite OK Audio](https://qoaformat.org/).


----



enum **LoopMode**: `🔗`




Audio does not loop.




Audio loops the data between `loop_begin` and `loop_end`, playing forward only.




Audio loops the data between `loop_begin` and `loop_end`, playing back and forth.




Audio loops the data between `loop_begin` and `loop_end`, playing backward only.


----



## Property Descriptions






- |void| **set_data**\ (\ value\: [PackedByteArray](class_packedbytearray.md)\ )
- [PackedByteArray](class_packedbytearray.md) **get_data**\ (\ )

Contains the audio data in bytes.

**Note:** If `format` is set to `FORMAT_8_BITS`, this property expects signed 8-bit PCM data. To convert from unsigned 8-bit PCM, subtract 128 from each byte.

**Note:** If `format` is set to `FORMAT_QOA`, this property expects data from a full QOA file.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedByteArray](class_packedbytearray.md) for more details.


----





- |void| **set_format**\ (\ value\: `Format`\ )
- `Format` **get_format**\ (\ )

Audio format.


----





- |void| **set_loop_begin**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_loop_begin**\ (\ )

The loop start point (in number of samples, relative to the beginning of the stream).


----





- |void| **set_loop_end**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_loop_end**\ (\ )

The loop end point (in number of samples, relative to the beginning of the stream).


----





- |void| **set_loop_mode**\ (\ value\: `LoopMode`\ )
- `LoopMode` **get_loop_mode**\ (\ )

The loop mode.


----





- |void| **set_mix_rate**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_mix_rate**\ (\ )

The sample rate for mixing this audio. Higher values require more storage space, but result in better quality.

In games, common sample rates in use are `11025`, `16000`, `22050`, `32000`, `44100`, and `48000`.

According to the [Nyquist-Shannon sampling theorem](https://en.wikipedia.org/wiki/Nyquist%E2%80%93Shannon_sampling_theorem), there is no quality difference to human hearing when going past 40,000 Hz (since most humans can only hear up to ~20,000 Hz, often less). If you are using lower-pitched sounds such as voices, lower sample rates such as `32000` or `22050` may be usable with no loss in quality.


----





- |void| **set_stereo**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_stereo**\ (\ )

If `true`, audio is stereo.


----





- |void| **set_tags**\ (\ value\: [Dictionary](class_dictionary.md)\ )
- [Dictionary](class_dictionary.md) **get_tags**\ (\ )

Contains user-defined tags if found in the WAV data.

Commonly used tags include `title`, `artist`, `album`, `tracknumber`, and `date` (`date` does not have a standard date format).

**Note:** No tag is *guaranteed* to be present in every file, so make sure to account for the keys not always existing.

**Note:** Only WAV files using a `LIST` chunk with an identifier of `INFO` to encode the tags are currently supported.


----



## Method Descriptions





Creates a new **AudioStreamWAV** instance from the given buffer. The buffer must contain WAV data.

The keys and values of `options` match the properties of [ResourceImporterWAV](class_resourceimporterwav.md). The usage of `options` is identical to `load_from_file()`.


----




Creates a new **AudioStreamWAV** instance from the given file path. The file must be in WAV format.

The keys and values of `options` match the properties of [ResourceImporterWAV](class_resourceimporterwav.md).

**Example:** Load the first file dropped as a WAV and play it:


```text
@onready var audio_player = $AudioStreamPlayer

func _ready():
    get_window().files_dropped.connect(_on_files_dropped)

func _on_files_dropped(files):
    if files[0].get_extension() == "wav":
        audio_player.stream = AudioStreamWAV.load_from_file(files[0], {
                "force/max_rate": true,
                "force/max_rate_hz": 11025
            })
        audio_player.play()
```


----




Saves the AudioStreamWAV as a WAV file to `path`. Samples with IMA ADPCM or Quite OK Audio formats can't be saved.

**Note:** A `.wav` extension is automatically appended to `path` if it is missing.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [AudioStream](class_audiostream.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AudioStreamPlayer](class_audiostreamplayer.md) · [AudioStreamPlayer2D](class_audiostreamplayer2d.md) · [AudioStreamPlayer3D](class_audiostreamplayer3d.md) · [AudioStreamGenerator](class_audiostreamgenerator.md) · [PackedByteArray](class_packedbytearray.md) · [int](class_int.md) · [bool](class_bool.md) · [Dictionary](class_dictionary.md) · [String](class_string.md) · [@GlobalScope](class_@globalscope.md) · [ResourceImporterWAV](class_resourceimporterwav.md) · [Audio streams](../tutorials/audio/audio_streams.md) · [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)
