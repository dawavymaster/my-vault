---
title: "Godot 4.7 - AudioStreamGeneratorPlayback"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "audio"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_audiostreamgeneratorplayback.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_audiostreamgeneratorplayback.rst) · [Unmodified local source](../../Source%20Files/classes/class_audiostreamgeneratorplayback.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AudioStreamGeneratorPlayback


**Inherits:** [AudioStreamPlaybackResampled](https://docs.godotengine.org/en/4.7/classes/class_audiostreamplaybackresampled.html) **<** [AudioStreamPlayback](class_audiostreamplayback.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Plays back audio generated using [AudioStreamGenerator](class_audiostreamgenerator.md).



## Description


This class is meant to be used with [AudioStreamGenerator](class_audiostreamgenerator.md) to play back the generated audio in real-time.



## Tutorials


- [Audio Generator Demo](https://godotengine.org/asset-library/asset/2759)

- [Godot 3.2 will get new audio features](https://godotengine.org/article/godot-32-will-get-new-audio-features)



## Methods




```text
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`can_push_buffer<class_AudioStreamGeneratorPlayback_method_can_push_buffer>`\ (\ amount\: :ref:`int<class_int>`\ ) |const|               |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`clear_buffer<class_AudioStreamGeneratorPlayback_method_clear_buffer>`\ (\ )                                                             |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`   | :ref:`get_frames_available<class_AudioStreamGeneratorPlayback_method_get_frames_available>`\ (\ ) |const|                                     |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`   | :ref:`get_skips<class_AudioStreamGeneratorPlayback_method_get_skips>`\ (\ ) |const|                                                           |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`push_buffer<class_AudioStreamGeneratorPlayback_method_push_buffer>`\ (\ frames\: :ref:`PackedVector2Array<class_PackedVector2Array>`\ ) |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`push_frame<class_AudioStreamGeneratorPlayback_method_push_frame>`\ (\ frame\: :ref:`Vector2<class_Vector2>`\ )                          |
+-------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Returns `true` if a buffer of the size `amount` can be pushed to the audio sample data buffer without overflowing it, `false` otherwise.


----



|void| **clear_buffer**\ (\ ) `🔗`

Clears the audio sample data buffer.


----




Returns the number of frames that can be pushed to the audio sample data buffer without overflowing it. If the result is `0`, the buffer is full.


----




Returns the number of times the playback skipped due to a buffer underrun in the audio sample data. This value is reset at the start of the playback.


----




Pushes several audio data frames to the buffer. This is usually more efficient than `push_frame()` in C# and compiled languages via GDExtension, but `push_buffer()` may be *less* efficient in GDScript.


----




Pushes a single audio data frame to the buffer. This is usually less efficient than `push_buffer()` in C# and compiled languages via GDExtension, but `push_frame()` may be *more* efficient in GDScript.

Related: [Audio hub](../../Topic%20Hubs/Audio.md) · [Library index](../../INDEX.md) · [AudioStreamPlayback](class_audiostreamplayback.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AudioStreamGenerator](class_audiostreamgenerator.md) · [bool](class_bool.md) · [int](class_int.md) · [PackedVector2Array](class_packedvector2array.md) · [Vector2](class_vector2.md)
