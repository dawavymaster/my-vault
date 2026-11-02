---
title: "Godot 4.7 - AudioStream"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audiostream.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audiostream.rst) · [Unmodified local source](../../Source%20Files/classes/class_audiostream.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioStream


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [AudioStreamGenerator](class_audiostreamgenerator.md), [AudioStreamInteractive](class_audiostreaminteractive.md), [AudioStreamMicrophone](https://docs.godotengine.org/en/4.7/classes/class_audiostreammicrophone.html), [AudioStreamMP3](class_audiostreammp3.md), [AudioStreamOggVorbis](class_audiostreamoggvorbis.md), [AudioStreamPlaylist](class_audiostreamplaylist.md), [AudioStreamPolyphonic](https://docs.godotengine.org/en/4.7/classes/class_audiostreampolyphonic.html), [AudioStreamRandomizer](class_audiostreamrandomizer.md), [AudioStreamSynchronized](https://docs.godotengine.org/en/4.7/classes/class_audiostreamsynchronized.html), [AudioStreamWAV](class_audiostreamwav.md)

Base class for audio streams.



## Description


Base class for audio streams. Audio streams are used for sound effects and music playback, and support WAV (via [AudioStreamWAV](class_audiostreamwav.md)), Ogg (via [AudioStreamOggVorbis](class_audiostreamoggvorbis.md)), and MP3 (via [AudioStreamMP3](class_audiostreammp3.md)) file formats.



## Tutorials


- [Audio streams](../tutorials/audio/audio_streams.md)

- [Audio Generator Demo](https://godotengine.org/asset-library/asset/2759)

- [Audio Microphone Record Demo](https://godotengine.org/asset-library/asset/2760)

- [Audio Spectrum Visualizer Demo](https://godotengine.org/asset-library/asset/2762)



## Methods




```text
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                            | :ref:`_get_bar_beats<class_AudioStream_private_method__get_bar_beats>`\ (\ ) |virtual| |const|                          |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                            | :ref:`_get_beat_count<class_AudioStream_private_method__get_beat_count>`\ (\ ) |virtual| |const|                        |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                        | :ref:`_get_bpm<class_AudioStream_private_method__get_bpm>`\ (\ ) |virtual| |const|                                      |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                        | :ref:`_get_length<class_AudioStream_private_method__get_length>`\ (\ ) |virtual| |const|                                |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Dictionary<class_Dictionary>`\] | :ref:`_get_parameter_list<class_AudioStream_private_method__get_parameter_list>`\ (\ ) |virtual| |const|                |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                      | :ref:`_get_stream_name<class_AudioStream_private_method__get_stream_name>`\ (\ ) |virtual| |const|                      |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>`                              | :ref:`_get_tags<class_AudioStream_private_method__get_tags>`\ (\ ) |virtual| |const|                                    |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`_has_loop<class_AudioStream_private_method__has_loop>`\ (\ ) |virtual| |const|                                    |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
| :ref:`AudioStreamPlayback<class_AudioStreamPlayback>`            | :ref:`_instantiate_playback<class_AudioStream_private_method__instantiate_playback>`\ (\ ) |virtual| |required| |const| |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`_is_monophonic<class_AudioStream_private_method__is_monophonic>`\ (\ ) |virtual| |const|                          |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`can_be_sampled<class_AudioStream_method_can_be_sampled>`\ (\ ) |const|                                            |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
| :ref:`AudioSample<class_AudioSample>`                            | :ref:`generate_sample<class_AudioStream_method_generate_sample>`\ (\ ) |const|                                          |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                        | :ref:`get_length<class_AudioStream_method_get_length>`\ (\ ) |const|                                                    |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
| :ref:`AudioStreamPlayback<class_AudioStreamPlayback>`            | :ref:`instantiate_playback<class_AudioStream_method_instantiate_playback>`\ (\ )                                        |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`is_meta_stream<class_AudioStream_method_is_meta_stream>`\ (\ ) |const|                                            |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`is_monophonic<class_AudioStream_method_is_monophonic>`\ (\ ) |const|                                              |
+------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**parameter_list_changed**\ (\ ) `🔗`

Signal to be emitted to notify when the parameter list changed.


----



## Method Descriptions





Override this method to return the bar beats of this stream.


----




Overridable method. Should return the total number of beats of this audio stream. Used by the engine to determine the position of every beat.

Ideally, the returned value should be based off the stream's sample rate ([AudioStreamWAV.mix_rate](class_audiostreamwav.md), for example).


----




Overridable method. Should return the tempo of this audio stream, in beats per minute (BPM). Used by the engine to determine the position of every beat.

Ideally, the returned value should be based off the stream's sample rate ([AudioStreamWAV.mix_rate](class_audiostreamwav.md), for example).


----




Override this method to customize the returned value of `get_length()`. Should return the length of this audio stream, in seconds.


----




Return the controllable parameters of this stream. This array contains dictionaries with a property info description format (see [Object.get_property_list()](class_object.md)). Additionally, the default value for this parameter must be added tho each dictionary in "default_value" field.


----




Override this method to customize the name assigned to this audio stream. Unused by the engine.


----




Override this method to customize the tags for this audio stream. Should return a [Dictionary](class_dictionary.md) of strings with the tag as the key and its content as the value.

Commonly used tags include `title`, `artist`, `album`, `tracknumber`, and `date`.


----




Override this method to return `true` if this stream has a loop.


----




Override this method to customize the returned value of `instantiate_playback()`. Should return a new [AudioStreamPlayback](class_audiostreamplayback.md) created when the stream is played (such as by an [AudioStreamPlayer](class_audiostreamplayer.md)).


----




Override this method to customize the returned value of `is_monophonic()`. Should return `true` if this audio stream only supports one channel.


----




**Experimental:** This method may be changed or removed in future versions.

Returns if the current **AudioStream** can be used as a sample. Only static streams can be sampled.


----




**Experimental:** This method may be changed or removed in future versions.

Generates an [AudioSample](https://docs.godotengine.org/en/4.7/classes/class_audiosample.html) based on the current stream.


----




Returns the length of the audio stream in seconds. If this stream is an [AudioStreamRandomizer](class_audiostreamrandomizer.md), returns the length of the last played stream. If this stream has an indefinite length (such as for [AudioStreamGenerator](class_audiostreamgenerator.md) and [AudioStreamMicrophone](https://docs.godotengine.org/en/4.7/classes/class_audiostreammicrophone.html)), returns `0.0`.


----




Returns a newly created [AudioStreamPlayback](class_audiostreamplayback.md) intended to play this audio stream. Useful for when you want to extend `_instantiate_playback()` but call `instantiate_playback()` from an internally held AudioStream subresource. An example of this can be found in the source code for `AudioStreamRandomPitch::instantiate_playback`.


----




Returns `true` if the stream is a collection of other streams, `false` otherwise.


----




Returns `true` if this audio stream only supports one channel (*monophony*), or `false` if the audio stream supports two or more channels (*polyphony*).

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AudioStreamGenerator](class_audiostreamgenerator.md) · [AudioStreamInteractive](class_audiostreaminteractive.md) · [AudioStreamMP3](class_audiostreammp3.md) · [AudioStreamOggVorbis](class_audiostreamoggvorbis.md) · [AudioStreamPlaylist](class_audiostreamplaylist.md) · [AudioStreamRandomizer](class_audiostreamrandomizer.md) · [AudioStreamWAV](class_audiostreamwav.md) · [int](class_int.md) · [float](class_float.md) · [Array](class_array.md) · [Dictionary](class_dictionary.md) · [String](class_string.md) · [bool](class_bool.md) · [AudioStreamPlayback](class_audiostreamplayback.md) · [AudioStreamPlayer](class_audiostreamplayer.md) · [Audio streams](../tutorials/audio/audio_streams.md)
