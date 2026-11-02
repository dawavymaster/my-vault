---
title: "Godot 4.7 - MultiplayerPeerExtension"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "networking"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_multiplayerpeerextension.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_multiplayerpeerextension.rst) · [Unmodified local source](../../Source%20Files/classes/class_multiplayerpeerextension.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# MultiplayerPeerExtension


**Inherits:** [MultiplayerPeer](class_multiplayerpeer.md) **<** [PacketPeer](class_packetpeer.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Class that can be inherited to implement custom multiplayer API networking layers via GDExtension.



## Description


This class is designed to be inherited from a GDExtension plugin to implement custom networking layers for the multiplayer API (such as WebRTC). All the methods below **must** be implemented to have a working custom multiplayer implementation. See also [MultiplayerAPI](class_multiplayerapi.md).



## Methods




```text
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                         | :ref:`_close<class_MultiplayerPeerExtension_private_method__close>`\ (\ ) |virtual| |required|                                                                                        |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                         | :ref:`_disconnect_peer<class_MultiplayerPeerExtension_private_method__disconnect_peer>`\ (\ peer\: :ref:`int<class_int>`, force\: :ref:`bool<class_bool>`\ ) |virtual| |required|     |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                          | :ref:`_get_available_packet_count<class_MultiplayerPeerExtension_private_method__get_available_packet_count>`\ (\ ) |virtual| |required| |const|                                      |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`ConnectionStatus<enum_MultiplayerPeer_ConnectionStatus>` | :ref:`_get_connection_status<class_MultiplayerPeerExtension_private_method__get_connection_status>`\ (\ ) |virtual| |required| |const|                                                |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                          | :ref:`_get_max_packet_size<class_MultiplayerPeerExtension_private_method__get_max_packet_size>`\ (\ ) |virtual| |required| |const|                                                    |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`                          | :ref:`_get_packet<class_MultiplayerPeerExtension_private_method__get_packet>`\ (\ r_buffer\: ``const uint8_t **``, r_buffer_size\: ``int32_t*``\ ) |virtual|                          |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                          | :ref:`_get_packet_channel<class_MultiplayerPeerExtension_private_method__get_packet_channel>`\ (\ ) |virtual| |required| |const|                                                      |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TransferMode<enum_MultiplayerPeer_TransferMode>`         | :ref:`_get_packet_mode<class_MultiplayerPeerExtension_private_method__get_packet_mode>`\ (\ ) |virtual| |required| |const|                                                            |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                          | :ref:`_get_packet_peer<class_MultiplayerPeerExtension_private_method__get_packet_peer>`\ (\ ) |virtual| |required| |const|                                                            |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedByteArray<class_PackedByteArray>`                  | :ref:`_get_packet_script<class_MultiplayerPeerExtension_private_method__get_packet_script>`\ (\ ) |virtual|                                                                           |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                          | :ref:`_get_transfer_channel<class_MultiplayerPeerExtension_private_method__get_transfer_channel>`\ (\ ) |virtual| |required| |const|                                                  |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TransferMode<enum_MultiplayerPeer_TransferMode>`         | :ref:`_get_transfer_mode<class_MultiplayerPeerExtension_private_method__get_transfer_mode>`\ (\ ) |virtual| |required| |const|                                                        |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                          | :ref:`_get_unique_id<class_MultiplayerPeerExtension_private_method__get_unique_id>`\ (\ ) |virtual| |required| |const|                                                                |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                        | :ref:`_is_refusing_new_connections<class_MultiplayerPeerExtension_private_method__is_refusing_new_connections>`\ (\ ) |virtual| |const|                                               |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                        | :ref:`_is_server<class_MultiplayerPeerExtension_private_method__is_server>`\ (\ ) |virtual| |required| |const|                                                                        |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                        | :ref:`_is_server_relay_supported<class_MultiplayerPeerExtension_private_method__is_server_relay_supported>`\ (\ ) |virtual| |const|                                                   |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                         | :ref:`_poll<class_MultiplayerPeerExtension_private_method__poll>`\ (\ ) |virtual| |required|                                                                                          |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`                          | :ref:`_put_packet<class_MultiplayerPeerExtension_private_method__put_packet>`\ (\ buffer\: ``const uint8_t*``, buffer_size\: :ref:`int<class_int>`\ ) |virtual|                       |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`                          | :ref:`_put_packet_script<class_MultiplayerPeerExtension_private_method__put_packet_script>`\ (\ buffer\: :ref:`PackedByteArray<class_PackedByteArray>`\ ) |virtual|                   |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                         | :ref:`_set_refuse_new_connections<class_MultiplayerPeerExtension_private_method__set_refuse_new_connections>`\ (\ enable\: :ref:`bool<class_bool>`\ ) |virtual|                       |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                         | :ref:`_set_target_peer<class_MultiplayerPeerExtension_private_method__set_target_peer>`\ (\ peer\: :ref:`int<class_int>`\ ) |virtual| |required|                                      |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                         | :ref:`_set_transfer_channel<class_MultiplayerPeerExtension_private_method__set_transfer_channel>`\ (\ channel\: :ref:`int<class_int>`\ ) |virtual| |required|                         |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                         | :ref:`_set_transfer_mode<class_MultiplayerPeerExtension_private_method__set_transfer_mode>`\ (\ mode\: :ref:`TransferMode<enum_MultiplayerPeer_TransferMode>`\ ) |virtual| |required| |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions




|void| **_close**\ (\ ) |virtual| |required| `🔗`

Called when the multiplayer peer should be immediately closed (see [MultiplayerPeer.close()](class_multiplayerpeer.md)).


----



|void| **_disconnect_peer**\ (\ peer\: [int](class_int.md), force\: [bool](class_bool.md)\ ) |virtual| |required| `🔗`

Called when the connected `peer` should be forcibly disconnected (see [MultiplayerPeer.disconnect_peer()](class_multiplayerpeer.md)).


----




Called when the available packet count is internally requested by the [MultiplayerAPI](class_multiplayerapi.md).


----




Called when the connection status is requested on the [MultiplayerPeer](class_multiplayerpeer.md) (see [MultiplayerPeer.get_connection_status()](class_multiplayerpeer.md)).


----




Called when the maximum allowed packet size (in bytes) is requested by the [MultiplayerAPI](class_multiplayerapi.md).


----




Called when a packet needs to be received by the [MultiplayerAPI](class_multiplayerapi.md), with `r_buffer_size` being the size of the binary `r_buffer` in bytes.


----




Called to get the channel over which the next available packet was received. See [MultiplayerPeer.get_packet_channel()](class_multiplayerpeer.md).


----




Called to get the transfer mode the remote peer used to send the next available packet. See [MultiplayerPeer.get_packet_mode()](class_multiplayerpeer.md).


----




Called when the ID of the [MultiplayerPeer](class_multiplayerpeer.md) who sent the most recent packet is requested (see [MultiplayerPeer.get_packet_peer()](class_multiplayerpeer.md)).


----




Called when a packet needs to be received by the [MultiplayerAPI](class_multiplayerapi.md), if `_get_packet()` isn't implemented. Use this when extending this class via GDScript.


----




Called when the transfer channel to use is read on this [MultiplayerPeer](class_multiplayerpeer.md) (see [MultiplayerPeer.transfer_channel](class_multiplayerpeer.md)).


----




Called when the transfer mode to use is read on this [MultiplayerPeer](class_multiplayerpeer.md) (see [MultiplayerPeer.transfer_mode](class_multiplayerpeer.md)).


----




Called when the unique ID of this [MultiplayerPeer](class_multiplayerpeer.md) is requested (see [MultiplayerPeer.get_unique_id()](class_multiplayerpeer.md)). The value must be between `1` and `2147483647`.


----




Called when the "refuse new connections" status is requested on this [MultiplayerPeer](class_multiplayerpeer.md) (see [MultiplayerPeer.refuse_new_connections](class_multiplayerpeer.md)).


----




Called when the "is server" status is requested on the [MultiplayerAPI](class_multiplayerapi.md). See [MultiplayerAPI.is_server()](class_multiplayerapi.md).


----




Called to check if the server can act as a relay in the current configuration. See [MultiplayerPeer.is_server_relay_supported()](class_multiplayerpeer.md).


----



|void| **_poll**\ (\ ) |virtual| |required| `🔗`

Called when the [MultiplayerAPI](class_multiplayerapi.md) is polled. See [MultiplayerAPI.poll()](class_multiplayerapi.md).


----




Called when a packet needs to be sent by the [MultiplayerAPI](class_multiplayerapi.md), with `buffer_size` being the size of the binary `buffer` in bytes.


----




Called when a packet needs to be sent by the [MultiplayerAPI](class_multiplayerapi.md), if `_put_packet()` isn't implemented. Use this when extending this class via GDScript.


----



|void| **_set_refuse_new_connections**\ (\ enable\: [bool](class_bool.md)\ ) |virtual| `🔗`

Called when the "refuse new connections" status is set on this [MultiplayerPeer](class_multiplayerpeer.md) (see [MultiplayerPeer.refuse_new_connections](class_multiplayerpeer.md)).


----



|void| **_set_target_peer**\ (\ peer\: [int](class_int.md)\ ) |virtual| |required| `🔗`

Called when the target peer to use is set for this [MultiplayerPeer](class_multiplayerpeer.md) (see [MultiplayerPeer.set_target_peer()](class_multiplayerpeer.md)).


----



|void| **_set_transfer_channel**\ (\ channel\: [int](class_int.md)\ ) |virtual| |required| `🔗`

Called when the channel to use is set for this [MultiplayerPeer](class_multiplayerpeer.md) (see [MultiplayerPeer.transfer_channel](class_multiplayerpeer.md)).


----



|void| **_set_transfer_mode**\ (\ mode\: [TransferMode](class_multiplayerpeer.md)\ ) |virtual| |required| `🔗`

Called when the transfer mode is set on this [MultiplayerPeer](class_multiplayerpeer.md) (see [MultiplayerPeer.transfer_mode](class_multiplayerpeer.md)).

Related: [Networking hub](../../Topic%20Hubs/Networking.md) · [Library index](../../INDEX.md) · [MultiplayerPeer](class_multiplayerpeer.md) · [PacketPeer](class_packetpeer.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [MultiplayerAPI](class_multiplayerapi.md) · [int](class_int.md) · [bool](class_bool.md) · [@GlobalScope](class_@globalscope.md) · [PackedByteArray](class_packedbytearray.md)
