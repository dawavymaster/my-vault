---
title: "Godot 4.7 - StreamPeer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "networking"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_streampeer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_streampeer.rst) · [Unmodified local source](../../Source%20Files/classes/class_streampeer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# StreamPeer


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [StreamPeerBuffer](class_streampeerbuffer.md), [StreamPeerExtension](https://docs.godotengine.org/en/4.7/classes/class_streampeerextension.html), [StreamPeerGZIP](class_streampeergzip.md), [StreamPeerSocket](https://docs.godotengine.org/en/4.7/classes/class_streampeersocket.html), [StreamPeerTLS](class_streampeertls.md)

Abstract base class for interacting with streams.



## Description


StreamPeer is an abstract base class mostly used for stream-based protocols (such as TCP). It provides an API for sending and receiving data through streams as raw data or strings.

**Note:** When exporting to Android, make sure to enable the `INTERNET` permission in the Android export preset before exporting the project or using one-click deploy. Otherwise, network communication of any kind will be blocked by Android.



## Properties




```text
+-------------------------+---------------------------------------------------------+-----------+
| :ref:`bool<class_bool>` | :ref:`big_endian<class_StreamPeer_property_big_endian>` | ``false`` |
+-------------------------+---------------------------------------------------------+-----------+
```




## Methods




```text
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                 | :ref:`get_8<class_StreamPeer_method_get_8>`\ (\ )                                                                                            |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                 | :ref:`get_16<class_StreamPeer_method_get_16>`\ (\ )                                                                                          |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                 | :ref:`get_32<class_StreamPeer_method_get_32>`\ (\ )                                                                                          |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                 | :ref:`get_64<class_StreamPeer_method_get_64>`\ (\ )                                                                                          |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                 | :ref:`get_available_bytes<class_StreamPeer_method_get_available_bytes>`\ (\ ) |const|                                                        |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`             | :ref:`get_data<class_StreamPeer_method_get_data>`\ (\ bytes\: :ref:`int<class_int>`\ )                                                       |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`             | :ref:`get_double<class_StreamPeer_method_get_double>`\ (\ )                                                                                  |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`             | :ref:`get_float<class_StreamPeer_method_get_float>`\ (\ )                                                                                    |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`             | :ref:`get_half<class_StreamPeer_method_get_half>`\ (\ )                                                                                      |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`             | :ref:`get_partial_data<class_StreamPeer_method_get_partial_data>`\ (\ bytes\: :ref:`int<class_int>`\ )                                       |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`           | :ref:`get_string<class_StreamPeer_method_get_string>`\ (\ bytes\: :ref:`int<class_int>` = -1\ )                                              |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                 | :ref:`get_u8<class_StreamPeer_method_get_u8>`\ (\ )                                                                                          |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                 | :ref:`get_u16<class_StreamPeer_method_get_u16>`\ (\ )                                                                                        |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                 | :ref:`get_u32<class_StreamPeer_method_get_u32>`\ (\ )                                                                                        |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                 | :ref:`get_u64<class_StreamPeer_method_get_u64>`\ (\ )                                                                                        |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`           | :ref:`get_utf8_string<class_StreamPeer_method_get_utf8_string>`\ (\ bytes\: :ref:`int<class_int>` = -1\ )                                    |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`         | :ref:`get_var<class_StreamPeer_method_get_var>`\ (\ allow_objects\: :ref:`bool<class_bool>` = false\ )                                       |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`put_8<class_StreamPeer_method_put_8>`\ (\ value\: :ref:`int<class_int>`\ )                                                             |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`put_16<class_StreamPeer_method_put_16>`\ (\ value\: :ref:`int<class_int>`\ )                                                           |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`put_32<class_StreamPeer_method_put_32>`\ (\ value\: :ref:`int<class_int>`\ )                                                           |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`put_64<class_StreamPeer_method_put_64>`\ (\ value\: :ref:`int<class_int>`\ )                                                           |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`put_data<class_StreamPeer_method_put_data>`\ (\ data\: :ref:`PackedByteArray<class_PackedByteArray>`\ )                                |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`put_double<class_StreamPeer_method_put_double>`\ (\ value\: :ref:`float<class_float>`\ )                                               |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`put_float<class_StreamPeer_method_put_float>`\ (\ value\: :ref:`float<class_float>`\ )                                                 |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`put_half<class_StreamPeer_method_put_half>`\ (\ value\: :ref:`float<class_float>`\ )                                                   |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`             | :ref:`put_partial_data<class_StreamPeer_method_put_partial_data>`\ (\ data\: :ref:`PackedByteArray<class_PackedByteArray>`\ )                |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`put_string<class_StreamPeer_method_put_string>`\ (\ value\: :ref:`String<class_String>`\ )                                             |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`put_u8<class_StreamPeer_method_put_u8>`\ (\ value\: :ref:`int<class_int>`\ )                                                           |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`put_u16<class_StreamPeer_method_put_u16>`\ (\ value\: :ref:`int<class_int>`\ )                                                         |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`put_u32<class_StreamPeer_method_put_u32>`\ (\ value\: :ref:`int<class_int>`\ )                                                         |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`put_u64<class_StreamPeer_method_put_u64>`\ (\ value\: :ref:`int<class_int>`\ )                                                         |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`put_utf8_string<class_StreamPeer_method_put_utf8_string>`\ (\ value\: :ref:`String<class_String>`\ )                                   |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`put_var<class_StreamPeer_method_put_var>`\ (\ value\: :ref:`Variant<class_Variant>`, full_objects\: :ref:`bool<class_bool>` = false\ ) |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_big_endian**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_big_endian_enabled**\ (\ )

If `true`, this **StreamPeer** will using big-endian format for encoding and decoding.


----



## Method Descriptions





Gets a signed byte from the stream.


----




Gets a signed 16-bit value from the stream.


----




Gets a signed 32-bit value from the stream.


----




Gets a signed 64-bit value from the stream.


----




Returns the number of bytes this **StreamPeer** has available.


----




Returns a chunk data with the received bytes, as an [Array](class_array.md) containing two elements: an [Error](class_@globalscope.md) constant and a [PackedByteArray](class_packedbytearray.md). `bytes` is the number of bytes to be received. If not enough bytes are available, the function will block until the desired amount is received.


----




Gets a double-precision float from the stream.


----




Gets a single-precision float from the stream.


----




Gets a half-precision float from the stream.


----




Returns a chunk data with the received bytes, as an [Array](class_array.md) containing two elements: an [Error](class_@globalscope.md) constant and a [PackedByteArray](class_packedbytearray.md). `bytes` is the number of bytes to be received. If not enough bytes are available, the function will return how many were actually received.


----




Gets an ASCII string with byte-length `bytes` from the stream. If `bytes` is negative (default) the length will be read from the stream using the reverse process of `put_string()`.


----




Gets an unsigned byte from the stream.


----




Gets an unsigned 16-bit value from the stream.


----




Gets an unsigned 32-bit value from the stream.


----




Gets an unsigned 64-bit value from the stream.


----




Gets a UTF-8 string with byte-length `bytes` from the stream (this decodes the string sent as UTF-8). If `bytes` is negative (default) the length will be read from the stream using the reverse process of `put_utf8_string()`.


----




Gets a Variant from the stream. If `allow_objects` is `true`, decoding objects is allowed.

Internally, this uses the same decoding mechanism as the [@GlobalScope.bytes_to_var()](class_@globalscope.md) method.

**Warning:** Deserialized objects can contain code which gets executed. Do not use this option if the serialized object comes from untrusted sources to avoid potential security threats such as remote code execution.


----



|void| **put_8**\ (\ value\: [int](class_int.md)\ ) `🔗`

Puts a signed byte into the stream.


----



|void| **put_16**\ (\ value\: [int](class_int.md)\ ) `🔗`

Puts a signed 16-bit value into the stream.


----



|void| **put_32**\ (\ value\: [int](class_int.md)\ ) `🔗`

Puts a signed 32-bit value into the stream.


----



|void| **put_64**\ (\ value\: [int](class_int.md)\ ) `🔗`

Puts a signed 64-bit value into the stream.


----




Sends a chunk of data through the connection, blocking if necessary until the data is done sending. This function returns an [Error](class_@globalscope.md) code.


----



|void| **put_double**\ (\ value\: [float](class_float.md)\ ) `🔗`

Puts a double-precision float into the stream.


----



|void| **put_float**\ (\ value\: [float](class_float.md)\ ) `🔗`

Puts a single-precision float into the stream.


----



|void| **put_half**\ (\ value\: [float](class_float.md)\ ) `🔗`

Puts a half-precision float into the stream.


----




Sends a chunk of data through the connection. If all the data could not be sent at once, only part of it will. This function returns two values, an [Error](class_@globalscope.md) code and an integer, describing how much data was actually sent.


----



|void| **put_string**\ (\ value\: [String](class_string.md)\ ) `🔗`

Puts a zero-terminated ASCII string into the stream prepended by a 32-bit unsigned integer representing its size.

**Note:** To put an ASCII string without prepending its size, you can use `put_data()`:




```gdscript
put_data("Hello world".to_ascii_buffer())
```


```csharp
PutData("Hello World".ToAsciiBuffer());
```


----



|void| **put_u8**\ (\ value\: [int](class_int.md)\ ) `🔗`

Puts an unsigned byte into the stream.


----



|void| **put_u16**\ (\ value\: [int](class_int.md)\ ) `🔗`

Puts an unsigned 16-bit value into the stream.


----



|void| **put_u32**\ (\ value\: [int](class_int.md)\ ) `🔗`

Puts an unsigned 32-bit value into the stream.


----



|void| **put_u64**\ (\ value\: [int](class_int.md)\ ) `🔗`

Puts an unsigned 64-bit value into the stream.


----



|void| **put_utf8_string**\ (\ value\: [String](class_string.md)\ ) `🔗`

Puts a zero-terminated UTF-8 string into the stream prepended by a 32 bits unsigned integer representing its size.

**Note:** To put a UTF-8 string without prepending its size, you can use `put_data()`:




```gdscript
put_data("Hello world".to_utf8_buffer())
```


```csharp
PutData("Hello World".ToUtf8Buffer());
```


----



|void| **put_var**\ (\ value\: [Variant](class_variant.md), full_objects\: [bool](class_bool.md) = false\ ) `🔗`

Puts a Variant into the stream. If `full_objects` is `true` encoding objects is allowed (and can potentially include code).

Internally, this uses the same encoding mechanism as the [@GlobalScope.var_to_bytes()](class_@globalscope.md) method.

Related: [Networking hub](../../Topic%20Hubs/Networking.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [StreamPeerBuffer](class_streampeerbuffer.md) · [StreamPeerGZIP](class_streampeergzip.md) · [StreamPeerTLS](class_streampeertls.md) · [bool](class_bool.md) · [int](class_int.md) · [Array](class_array.md) · [float](class_float.md) · [String](class_string.md) · [Variant](class_variant.md) · [@GlobalScope](class_@globalscope.md) · [PackedByteArray](class_packedbytearray.md)
