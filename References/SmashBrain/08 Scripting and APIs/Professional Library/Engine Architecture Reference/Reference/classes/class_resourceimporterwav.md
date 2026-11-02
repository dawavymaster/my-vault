---
title: "Godot 4.7 - ResourceImporterWAV"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_resourceimporterwav.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_resourceimporterwav.rst) · [Unmodified local source](../../Source%20Files/classes/class_resourceimporterwav.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ResourceImporterWAV


**Inherits:** [ResourceImporter](class_resourceimporter.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Imports a WAV audio file for playback.



## Description


WAV is an uncompressed format, which can provide higher quality compared to Ogg Vorbis and MP3. It also has the lowest CPU cost to decode. This means high numbers of WAV sounds can be played at the same time, even on low-end devices.

By default, Godot imports WAV files using the lossy Quite OK Audio compression. You may change this by setting the `compress/mode` property.



## Tutorials


- [Importing audio samples](../tutorials/assets_pipeline/importing_audio_samples.md)



## Properties




```text
+---------------------------+--------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`     | :ref:`compress/mode<class_ResourceImporterWAV_property_compress/mode>`         | ``2``     |
+---------------------------+--------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`     | :ref:`edit/loop_begin<class_ResourceImporterWAV_property_edit/loop_begin>`     | ``0``     |
+---------------------------+--------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`     | :ref:`edit/loop_end<class_ResourceImporterWAV_property_edit/loop_end>`         | ``-1``    |
+---------------------------+--------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`     | :ref:`edit/loop_mode<class_ResourceImporterWAV_property_edit/loop_mode>`       | ``0``     |
+---------------------------+--------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`edit/normalize<class_ResourceImporterWAV_property_edit/normalize>`       | ``false`` |
+---------------------------+--------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`edit/trim<class_ResourceImporterWAV_property_edit/trim>`                 | ``false`` |
+---------------------------+--------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`force/8_bit<class_ResourceImporterWAV_property_force/8_bit>`             | ``false`` |
+---------------------------+--------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`force/max_rate<class_ResourceImporterWAV_property_force/max_rate>`       | ``false`` |
+---------------------------+--------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`force/max_rate_hz<class_ResourceImporterWAV_property_force/max_rate_hz>` | ``44100`` |
+---------------------------+--------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`force/mono<class_ResourceImporterWAV_property_force/mono>`               | ``false`` |
+---------------------------+--------------------------------------------------------------------------------+-----------+
```



----



## Property Descriptions





The compression mode to use on import.

- **PCM (Uncompressed):** Imports audio data without any form of compression, preserving the highest possible quality. It has the lowest CPU cost, but the highest memory usage.

- **IMA ADPCM:** Applies fast, lossy compression during import, noticeably decreasing the quality, but with low CPU cost and memory usage. Does not support seeking and only Forward loop mode is supported.

- **\ [Quite OK Audio](https://qoaformat.org/):** Also applies lossy compression on import, having a slightly higher CPU cost compared to IMA ADPCM, but much higher quality and the lowest memory usage.


----




The begin loop point to use when `edit/loop_mode` is **Forward**, **Ping-Pong**, or **Backward**. This is set in samples after the beginning of the audio file.


----




The end loop point to use when `edit/loop_mode` is **Forward**, **Ping-Pong**, or **Backward**. This is set in samples after the beginning of the audio file. A value of `-1` uses the end of the audio file as the end loop point.


----




Controls how audio should loop.

- **Detect From WAV:** Uses loop information from the WAV metadata.

- **Disabled:** Don't loop audio, even if the metadata indicates the file playback should loop.

- **Forward:** Standard audio looping. Plays the audio forward from the beginning to `edit/loop_end`, then returns to `edit/loop_begin` and repeats.

- **Ping-Pong:** Plays the audio forward until `edit/loop_end`, then backwards to `edit/loop_begin`, repeating this cycle.

- **Backward:** Plays the audio backwards from `edit/loop_end` to `edit/loop_begin`, then repeats.

**Note:** In [AudioStreamPlayer](class_audiostreamplayer.md), the [AudioStreamPlayer.finished](class_audiostreamplayer.md) signal won't be emitted for looping audio when it reaches the end of the audio file, as the audio will keep playing indefinitely.


----




If `true`, normalize the audio volume so that its peak volume is equal to 0 dB. When enabled, normalization will make audio sound louder depending on its original peak volume.


----




If `true`, automatically trim the beginning and end of the audio if it's lower than -50 dB after normalization (see `edit/normalize`). This prevents having files with silence at the beginning or end, which increases their size unnecessarily and adds latency to the moment they are played back. A fade-in/fade-out period of 500 samples is also used during trimming to avoid audible pops.


----




If `true`, forces the imported audio to use 8-bit quantization if the source file is 16-bit or higher.

Enabling this is generally not recommended, as 8-bit quantization decreases audio quality significantly. If you need smaller file sizes, consider using Ogg Vorbis or MP3 audio instead.


----




If set to a value greater than `0`, forces the audio's sample rate to be reduced to a value lower than or equal to the value specified in `force/max_rate_hz`.

This can decrease file size noticeably on certain sounds, without impacting quality depending on the actual sound's contents. See `Best practices <../tutorials/assets_pipeline/importing_audio_samples.html#doc-importing-audio-samples-best-practices>`__ for more information.


----




The frequency to limit the imported audio sample to (in Hz). Only effective if `force/max_rate` is `true`.


----




If `true`, forces the imported audio to be mono if the source file is stereo. This decreases the file size by 50% by merging the two channels into one.

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [ResourceImporter](class_resourceimporter.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [int](class_int.md) · [bool](class_bool.md) · [float](class_float.md) · [AudioStreamPlayer](class_audiostreamplayer.md) · [Importing audio samples](../tutorials/assets_pipeline/importing_audio_samples.md)
