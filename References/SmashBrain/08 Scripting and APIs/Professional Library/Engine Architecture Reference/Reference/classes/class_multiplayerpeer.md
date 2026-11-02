---
title: "Godot 4.7 - MultiplayerPeer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "networking"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_multiplayerpeer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_multiplayerpeer.rst) · [Unmodified local source](../../Source%20Files/classes/class_multiplayerpeer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# MultiplayerPeer


**Inherits:** [PacketPeer](class_packetpeer.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [ENetMultiplayerPeer](class_enetmultiplayerpeer.md), [MultiplayerPeerExtension](class_multiplayerpeerextension.md), [OfflineMultiplayerPeer](https://docs.godotengine.org/en/4.7/classes/class_offlinemultiplayerpeer.html), [WebRTCMultiplayerPeer](class_webrtcmultiplayerpeer.md), [WebSocketMultiplayerPeer](class_websocketmultiplayerpeer.md)

Abstract class for specialized [PacketPeer](class_packetpeer.md)\ s used by the [MultiplayerAPI](class_multiplayerapi.md).



## Description


Manages the connection with one or more remote peers acting as server or client and assigning unique IDs to each of them. See also [MultiplayerAPI](class_multiplayerapi.md).

**Note:** The [MultiplayerAPI](class_multiplayerapi.md) protocol is an implementation detail and isn't meant to be used by non-Godot servers. It may change without notice.

**Note:** When exporting to Android, make sure to enable the `INTERNET` permission in the Android export preset before exporting the project or using one-click deploy. Otherwise, network communication of any kind will be blocked by Android.



## Tutorials


- [High-level multiplayer](../tutorials/networking/high_level_multiplayer.md)



## Properties




```text
+--------------------------------------------------------+--------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                | :ref:`refuse_new_connections<class_MultiplayerPeer_property_refuse_new_connections>` | ``false`` |
+--------------------------------------------------------+--------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                                  | :ref:`transfer_channel<class_MultiplayerPeer_property_transfer_channel>`             | ``0``     |
+--------------------------------------------------------+--------------------------------------------------------------------------------------+-----------+
| :ref:`TransferMode<enum_MultiplayerPeer_TransferMode>` | :ref:`transfer_mode<class_MultiplayerPeer_property_transfer_mode>`                   | ``2``     |
+--------------------------------------------------------+--------------------------------------------------------------------------------------+-----------+
```




## Methods




```text
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                         | :ref:`close<class_MultiplayerPeer_method_close>`\ (\ )                                                                                            |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                         | :ref:`disconnect_peer<class_MultiplayerPeer_method_disconnect_peer>`\ (\ peer\: :ref:`int<class_int>`, force\: :ref:`bool<class_bool>` = false\ ) |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                          | :ref:`generate_unique_id<class_MultiplayerPeer_method_generate_unique_id>`\ (\ ) |const|                                                          |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`ConnectionStatus<enum_MultiplayerPeer_ConnectionStatus>` | :ref:`get_connection_status<class_MultiplayerPeer_method_get_connection_status>`\ (\ ) |const|                                                    |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                          | :ref:`get_packet_channel<class_MultiplayerPeer_method_get_packet_channel>`\ (\ ) |const|                                                          |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TransferMode<enum_MultiplayerPeer_TransferMode>`         | :ref:`get_packet_mode<class_MultiplayerPeer_method_get_packet_mode>`\ (\ ) |const|                                                                |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                          | :ref:`get_packet_peer<class_MultiplayerPeer_method_get_packet_peer>`\ (\ ) |const|                                                                |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                          | :ref:`get_unique_id<class_MultiplayerPeer_method_get_unique_id>`\ (\ ) |const|                                                                    |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                        | :ref:`is_server_relay_supported<class_MultiplayerPeer_method_is_server_relay_supported>`\ (\ ) |const|                                            |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                         | :ref:`poll<class_MultiplayerPeer_method_poll>`\ (\ )                                                                                              |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                         | :ref:`set_target_peer<class_MultiplayerPeer_method_set_target_peer>`\ (\ id\: :ref:`int<class_int>`\ )                                            |
+----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**peer_connected**\ (\ id\: [int](class_int.md)\ ) `🔗`

Emitted when a remote peer connects.


----



**peer_disconnected**\ (\ id\: [int](class_int.md)\ ) `🔗`

Emitted when a remote peer has disconnected.


----



## Enumerations




enum **ConnectionStatus**: `🔗`




The MultiplayerPeer is disconnected.




The MultiplayerPeer is currently connecting to a server.




This MultiplayerPeer is connected.


----



enum **TransferMode**: `🔗`




Packets are not acknowledged, no resend attempts are made for lost packets. Packets may arrive in any order. Potentially faster than `TRANSFER_MODE_UNRELIABLE_ORDERED`. Use for non-critical data, and always consider whether the order matters.




Packets are not acknowledged, no resend attempts are made for lost packets. Packets are received in the order they were sent in. Potentially faster than `TRANSFER_MODE_RELIABLE`. Use for non-critical data or data that would be outdated if received late due to resend attempt(s) anyway, for example movement and positional data.




Packets must be received and resend attempts should be made until the packets are acknowledged. Packets must be received in the order they were sent in. Most reliable transfer mode, but potentially the slowest due to the overhead. Use for critical data that must be transmitted and arrive in order, for example an ability being triggered or a chat message. Consider carefully if the information really is critical, and use sparingly.


----



## Constants




**TARGET_PEER_BROADCAST** = `0` `🔗`

Packets are sent to all connected peers.



**TARGET_PEER_SERVER** = `1` `🔗`

Packets are sent to the remote peer acting as server.


----



## Property Descriptions






- |void| **set_refuse_new_connections**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_refusing_new_connections**\ (\ )

If `true`, this **MultiplayerPeer** refuses new connections.


----





- |void| **set_transfer_channel**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_transfer_channel**\ (\ )

The channel to use to send packets. Many network APIs such as ENet and WebRTC allow the creation of multiple independent channels which behaves, in a way, like separate connections. This means that reliable data will only block delivery of other packets on that channel, and ordering will only be in respect to the channel the packet is being sent on. Using different channels to send **different and independent** state updates is a common way to optimize network usage and decrease latency in fast-paced games.

**Note:** The default channel (`0`) actually works as 3 separate channels (one for each `TransferMode`) so that `TRANSFER_MODE_RELIABLE` and `TRANSFER_MODE_UNRELIABLE_ORDERED` does not interact with each other by default. Refer to the specific network API documentation (e.g. ENet or WebRTC) to learn how to set up channels correctly.


----





- |void| **set_transfer_mode**\ (\ value\: `TransferMode`\ )
- `TransferMode` **get_transfer_mode**\ (\ )

The manner in which to send packets to the target peer. See the `set_target_peer()` method.


----



## Method Descriptions




|void| **close**\ (\ ) `🔗`

Immediately close the multiplayer peer returning to the state `CONNECTION_DISCONNECTED`. Connected peers will be dropped without emitting `peer_disconnected`.


----



|void| **disconnect_peer**\ (\ peer\: [int](class_int.md), force\: [bool](class_bool.md) = false\ ) `🔗`

Disconnects the given `peer` from this host. If `force` is `true` the `peer_disconnected` signal will not be emitted for this peer.


----




Returns a randomly generated integer that can be used as a network unique ID.


----




Returns the current state of the connection.


----




Returns the channel over which the next available packet was received. See [PacketPeer.get_available_packet_count()](class_packetpeer.md).


----




Returns the transfer mode the remote peer used to send the next available packet. See [PacketPeer.get_available_packet_count()](class_packetpeer.md).


----




Returns the ID of the **MultiplayerPeer** who sent the next available packet. See [PacketPeer.get_available_packet_count()](class_packetpeer.md).


----




Returns the ID of this **MultiplayerPeer**.


----




Returns `true` if the server can act as a relay in the current configuration. That is, if the higher level [MultiplayerAPI](class_multiplayerapi.md) should notify connected clients of other peers, and implement a relay protocol to allow communication between them.


----



|void| **poll**\ (\ ) `🔗`

Waits up to 1 second to receive a new network event.


----



|void| **set_target_peer**\ (\ id\: [int](class_int.md)\ ) `🔗`

Sets the peer to which packets will be sent.

The `id` can be one of: `TARGET_PEER_BROADCAST` to send to all connected peers, `TARGET_PEER_SERVER` to send to the peer acting as server, a valid peer ID to send to that specific peer, a negative peer ID to send to all peers except that one. By default, the target peer is `TARGET_PEER_BROADCAST`.

Related: [Networking hub](../../Topic%20Hubs/Networking.md) · [Library index](../../INDEX.md) · [PacketPeer](class_packetpeer.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [ENetMultiplayerPeer](class_enetmultiplayerpeer.md) · [MultiplayerPeerExtension](class_multiplayerpeerextension.md) · [WebRTCMultiplayerPeer](class_webrtcmultiplayerpeer.md) · [WebSocketMultiplayerPeer](class_websocketmultiplayerpeer.md) · [MultiplayerAPI](class_multiplayerapi.md) · [bool](class_bool.md) · [int](class_int.md) · [High-level multiplayer](../tutorials/networking/high_level_multiplayer.md)
