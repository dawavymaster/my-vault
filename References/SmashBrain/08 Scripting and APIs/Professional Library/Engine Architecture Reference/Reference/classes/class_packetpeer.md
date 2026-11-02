---
title: "Godot 4.7 - PacketPeer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "networking"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_packetpeer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_packetpeer.rst) · [Unmodified local source](../../Source%20Files/classes/class_packetpeer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# PacketPeer


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [ENetPacketPeer](class_enetpacketpeer.md), [MultiplayerPeer](class_multiplayerpeer.md), [PacketPeerDTLS](class_packetpeerdtls.md), [PacketPeerExtension](https://docs.godotengine.org/en/4.7/classes/class_packetpeerextension.html), [PacketPeerStream](https://docs.godotengine.org/en/4.7/classes/class_packetpeerstream.html), [PacketPeerUDP](class_packetpeerudp.md), [WebRTCDataChannel](class_webrtcdatachannel.md), [WebSocketPeer](class_websocketpeer.md)

Abstraction and base class for packet-based protocols.



## Description


PacketPeer is an abstraction and base class for packet-based protocols (such as UDP). It provides an API for sending and receiving packets both as raw data or variables. This makes it easy to transfer data over a protocol, without having to encode data as low-level bytes or having to worry about network ordering.

**Note:** When exporting to Android, make sure to enable the `INTERNET` permission in the Android export preset before exporting the project or using one-click deploy. Otherwise, network communication of any kind will be blocked by Android.



## Properties




```text
+-----------------------+---------------------------------------------------------------------------------+-------------+
| :ref:`int<class_int>` | :ref:`encode_buffer_max_size<class_PacketPeer_property_encode_buffer_max_size>` | ``8388608`` |
+-----------------------+---------------------------------------------------------------------------------+-------------+
```




## Methods




```text
+-----------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                         | :ref:`get_available_packet_count<class_PacketPeer_method_get_available_packet_count>`\ (\ ) |const|                                        |
+-----------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedByteArray<class_PackedByteArray>` | :ref:`get_packet<class_PacketPeer_method_get_packet>`\ (\ )                                                                                |
+-----------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`         | :ref:`get_packet_error<class_PacketPeer_method_get_packet_error>`\ (\ ) |const|                                                            |
+-----------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`                 | :ref:`get_var<class_PacketPeer_method_get_var>`\ (\ allow_objects\: :ref:`bool<class_bool>` = false\ )                                     |
+-----------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`         | :ref:`put_packet<class_PacketPeer_method_put_packet>`\ (\ buffer\: :ref:`PackedByteArray<class_PackedByteArray>`\ )                        |
+-----------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`         | :ref:`put_var<class_PacketPeer_method_put_var>`\ (\ var\: :ref:`Variant<class_Variant>`, full_objects\: :ref:`bool<class_bool>` = false\ ) |
+-----------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_encode_buffer_max_size**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_encode_buffer_max_size**\ (\ )

Maximum buffer size allowed when encoding [Variant](class_variant.md)\ s. Raise this value to support heavier memory allocations.

The `put_var()` method allocates memory on the stack, and the buffer used will grow automatically to the closest power of two to match the size of the [Variant](class_variant.md). If the [Variant](class_variant.md) is bigger than `encode_buffer_max_size`, the method will error out with [@GlobalScope.ERR_OUT_OF_MEMORY](class_@globalscope.md).


----



## Method Descriptions





Returns the number of packets currently available in the ring-buffer.


----




Gets a raw packet.


----




Returns the error state of the last packet received (via `get_packet()` and `get_var()`).


----




Gets a Variant. If `allow_objects` is `true`, decoding objects is allowed.

Internally, this uses the same decoding mechanism as the [@GlobalScope.bytes_to_var()](class_@globalscope.md) method.

**Warning:** Deserialized objects can contain code which gets executed. Do not use this option if the serialized object comes from untrusted sources to avoid potential security threats such as remote code execution.


----




Sends a raw packet.


----




Sends a [Variant](class_variant.md) as a packet. If `full_objects` is `true`, encoding objects is allowed (and can potentially include code).

Internally, this uses the same encoding mechanism as the [@GlobalScope.var_to_bytes()](class_@globalscope.md) method.

Related: [Networking hub](../../Topic%20Hubs/Networking.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [ENetPacketPeer](class_enetpacketpeer.md) · [MultiplayerPeer](class_multiplayerpeer.md) · [PacketPeerDTLS](class_packetpeerdtls.md) · [PacketPeerUDP](class_packetpeerudp.md) · [WebRTCDataChannel](class_webrtcdatachannel.md) · [WebSocketPeer](class_websocketpeer.md) · [int](class_int.md) · [PackedByteArray](class_packedbytearray.md) · [@GlobalScope](class_@globalscope.md) · [Variant](class_variant.md) · [bool](class_bool.md)
