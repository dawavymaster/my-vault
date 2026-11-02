---
title: "Godot 4.7 - StreamPeerGZIP"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "networking"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_streampeergzip.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_streampeergzip.rst) · [Unmodified local source](../../Source%20Files/classes/class_streampeergzip.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# StreamPeerGZIP


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [StreamPeer](class_streampeer.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A stream peer that handles GZIP and deflate compression/decompression.



## Description


This class allows to compress or decompress data using GZIP/deflate in a streaming fashion. This is particularly useful when compressing or decompressing files that have to be sent through the network without needing to allocate them all in memory.

After starting the stream via `start_compression()` (or `start_decompression()`), calling [StreamPeer.put_partial_data()](class_streampeer.md) on this stream will compress (or decompress) the data, writing it to the internal buffer. Calling [StreamPeer.get_available_bytes()](class_streampeer.md) will return the pending bytes in the internal buffer, and [StreamPeer.get_partial_data()](class_streampeer.md) will retrieve the compressed (or decompressed) bytes from it. When the stream is over, you must call `finish()` to ensure the internal buffer is properly flushed (make sure to call [StreamPeer.get_available_bytes()](class_streampeer.md) on last time to check if more data needs to be read after that).



## Methods




```text
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`clear<class_StreamPeerGZIP_method_clear>`\ (\ )                                                                                                                         |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`finish<class_StreamPeerGZIP_method_finish>`\ (\ )                                                                                                                       |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`start_compression<class_StreamPeerGZIP_method_start_compression>`\ (\ use_deflate\: :ref:`bool<class_bool>` = false, buffer_size\: :ref:`int<class_int>` = 65535\ )     |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`start_decompression<class_StreamPeerGZIP_method_start_decompression>`\ (\ use_deflate\: :ref:`bool<class_bool>` = false, buffer_size\: :ref:`int<class_int>` = 65535\ ) |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions




|void| **clear**\ (\ ) `🔗`

Clears this stream, resetting the internal state.


----




Finalizes the stream, compressing any buffered chunk left.

You must call it only when you are compressing.


----




Start the stream in compression mode with the given `buffer_size`, if `use_deflate` is `true` uses deflate instead of GZIP.


----




Start the stream in decompression mode with the given `buffer_size`, if `use_deflate` is `true` uses deflate instead of GZIP.

Related: [Networking hub](../../Topic%20Hubs/Networking.md) · [Library index](../../INDEX.md) · [StreamPeer](class_streampeer.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [@GlobalScope](class_@globalscope.md) · [bool](class_bool.md) · [int](class_int.md)
