---
title: "Godot 4.7 - WebRTCDataChannel"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "networking"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_webrtcdatachannel.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_webrtcdatachannel.rst) · [Unmodified local source](../../Source%20Files/classes/class_webrtcdatachannel.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# WebRTCDataChannel


**Inherits:** [PacketPeer](class_packetpeer.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [WebRTCDataChannelExtension](class_webrtcdatachannelextension.md)


	There is currently no description for this class. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!



## Properties




```text
+----------------------------------------------------+----------------------------------------------------------------+-------+
| :ref:`WriteMode<enum_WebRTCDataChannel_WriteMode>` | :ref:`write_mode<class_WebRTCDataChannel_property_write_mode>` | ``1`` |
+----------------------------------------------------+----------------------------------------------------------------+-------+
```




## Methods




```text
+----------------------------------------------------------+--------------------------------------------------------------------------------------------------------+
| |void|                                                   | :ref:`close<class_WebRTCDataChannel_method_close>`\ (\ )                                               |
+----------------------------------------------------------+--------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                    | :ref:`get_buffered_amount<class_WebRTCDataChannel_method_get_buffered_amount>`\ (\ ) |const|           |
+----------------------------------------------------------+--------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                    | :ref:`get_id<class_WebRTCDataChannel_method_get_id>`\ (\ ) |const|                                     |
+----------------------------------------------------------+--------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                              | :ref:`get_label<class_WebRTCDataChannel_method_get_label>`\ (\ ) |const|                               |
+----------------------------------------------------------+--------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                    | :ref:`get_max_packet_life_time<class_WebRTCDataChannel_method_get_max_packet_life_time>`\ (\ ) |const| |
+----------------------------------------------------------+--------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                    | :ref:`get_max_retransmits<class_WebRTCDataChannel_method_get_max_retransmits>`\ (\ ) |const|           |
+----------------------------------------------------------+--------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                              | :ref:`get_protocol<class_WebRTCDataChannel_method_get_protocol>`\ (\ ) |const|                         |
+----------------------------------------------------------+--------------------------------------------------------------------------------------------------------+
| :ref:`ChannelState<enum_WebRTCDataChannel_ChannelState>` | :ref:`get_ready_state<class_WebRTCDataChannel_method_get_ready_state>`\ (\ ) |const|                   |
+----------------------------------------------------------+--------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                  | :ref:`is_negotiated<class_WebRTCDataChannel_method_is_negotiated>`\ (\ ) |const|                       |
+----------------------------------------------------------+--------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                  | :ref:`is_ordered<class_WebRTCDataChannel_method_is_ordered>`\ (\ ) |const|                             |
+----------------------------------------------------------+--------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`                    | :ref:`poll<class_WebRTCDataChannel_method_poll>`\ (\ )                                                 |
+----------------------------------------------------------+--------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                  | :ref:`was_string_packet<class_WebRTCDataChannel_method_was_string_packet>`\ (\ ) |const|               |
+----------------------------------------------------------+--------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **WriteMode**: `🔗`




Tells the channel to send data over this channel as text. An external peer (non-Godot) would receive this as a string.




Tells the channel to send data over this channel as binary. An external peer (non-Godot) would receive this as array buffer or blob.


----



enum **ChannelState**: `🔗`




The channel was created, but it's still trying to connect.




The channel is currently open, and data can flow over it.




The channel is being closed, no new messages will be accepted, but those already in queue will be flushed.




The channel was closed, or connection failed.


----



## Property Descriptions






- |void| **set_write_mode**\ (\ value\: `WriteMode`\ )
- `WriteMode` **get_write_mode**\ (\ )

The transfer mode to use when sending outgoing packet. Either text or binary.


----



## Method Descriptions




|void| **close**\ (\ ) `🔗`

Closes this data channel, notifying the other peer.


----




Returns the number of bytes currently queued to be sent over this channel.


----




Returns the ID assigned to this channel during creation (or auto-assigned during negotiation).

If the channel is not negotiated out-of-band the ID will only be available after the connection is established (will return `65535` until then).


----




Returns the label assigned to this channel during creation.


----




Returns the `maxPacketLifeTime` value assigned to this channel during creation.

Will be `65535` if not specified.


----




Returns the `maxRetransmits` value assigned to this channel during creation.

Will be `65535` if not specified.


----




Returns the sub-protocol assigned to this channel during creation. An empty string if not specified.


----




Returns the current state of this channel.


----




Returns `true` if this channel was created with out-of-band configuration.


----




Returns `true` if this channel was created with ordering enabled (default).


----




Reserved, but not used for now.


----




Returns `true` if the last received packet was transferred as text. See `write_mode`.

Related: [Networking hub](../../Topic%20Hubs/Networking.md) · [Library index](../../INDEX.md) · [PacketPeer](class_packetpeer.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [WebRTCDataChannelExtension](class_webrtcdatachannelextension.md) · [int](class_int.md) · [String](class_string.md) · [bool](class_bool.md) · [@GlobalScope](class_@globalscope.md)
