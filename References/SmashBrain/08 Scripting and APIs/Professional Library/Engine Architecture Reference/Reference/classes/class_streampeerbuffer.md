---
title: "Godot 4.7 - StreamPeerBuffer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "networking"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_streampeerbuffer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_streampeerbuffer.rst) · [Unmodified local source](../../Source%20Files/classes/class_streampeerbuffer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# StreamPeerBuffer


**Inherits:** [StreamPeer](class_streampeer.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A stream peer used to handle binary data streams.



## Description


A data buffer stream peer that uses a byte array as the stream. This object can be used to handle binary data from network sessions. To handle binary data stored in files, [FileAccess](class_fileaccess.md) can be used directly.

A **StreamPeerBuffer** object keeps an internal cursor which is the offset in bytes to the start of the buffer. Get and put operations are performed at the cursor position and will move the cursor accordingly.



## Properties




```text
+-----------------------------------------------+---------------------------------------------------------------+-----------------------+
| :ref:`PackedByteArray<class_PackedByteArray>` | :ref:`data_array<class_StreamPeerBuffer_property_data_array>` | ``PackedByteArray()`` |
+-----------------------------------------------+---------------------------------------------------------------+-----------------------+
```




## Methods




```text
+-------------------------------------------------+-----------------------------------------------------------------------------------------+
| |void|                                          | :ref:`clear<class_StreamPeerBuffer_method_clear>`\ (\ )                                 |
+-------------------------------------------------+-----------------------------------------------------------------------------------------+
| :ref:`StreamPeerBuffer<class_StreamPeerBuffer>` | :ref:`duplicate<class_StreamPeerBuffer_method_duplicate>`\ (\ ) |const|                 |
+-------------------------------------------------+-----------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                           | :ref:`get_position<class_StreamPeerBuffer_method_get_position>`\ (\ ) |const|           |
+-------------------------------------------------+-----------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                           | :ref:`get_size<class_StreamPeerBuffer_method_get_size>`\ (\ ) |const|                   |
+-------------------------------------------------+-----------------------------------------------------------------------------------------+
| |void|                                          | :ref:`resize<class_StreamPeerBuffer_method_resize>`\ (\ size\: :ref:`int<class_int>`\ ) |
+-------------------------------------------------+-----------------------------------------------------------------------------------------+
| |void|                                          | :ref:`seek<class_StreamPeerBuffer_method_seek>`\ (\ position\: :ref:`int<class_int>`\ ) |
+-------------------------------------------------+-----------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_data_array**\ (\ value\: [PackedByteArray](class_packedbytearray.md)\ )
- [PackedByteArray](class_packedbytearray.md) **get_data_array**\ (\ )

The underlying data buffer. Setting this value resets the cursor.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedByteArray](class_packedbytearray.md) for more details.


----



## Method Descriptions




|void| **clear**\ (\ ) `🔗`

Clears the `data_array` and resets the cursor.


----




Returns a new **StreamPeerBuffer** with the same `data_array` content.


----




Returns the current cursor position.


----




Returns the size of `data_array`.


----



|void| **resize**\ (\ size\: [int](class_int.md)\ ) `🔗`

Resizes the `data_array`. This *doesn't* update the cursor.


----



|void| **seek**\ (\ position\: [int](class_int.md)\ ) `🔗`

Moves the cursor to the specified position. `position` must be a valid index of `data_array`.

Related: [Networking hub](../../Topic%20Hubs/Networking.md) · [Library index](../../INDEX.md) · [StreamPeer](class_streampeer.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [FileAccess](class_fileaccess.md) · [PackedByteArray](class_packedbytearray.md) · [int](class_int.md)
