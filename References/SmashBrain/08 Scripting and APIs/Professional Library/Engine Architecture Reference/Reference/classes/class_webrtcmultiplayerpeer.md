---
title: "Godot 4.7 - WebRTCMultiplayerPeer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "networking"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_webrtcmultiplayerpeer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_webrtcmultiplayerpeer.rst) · [Unmodified local source](../../Source%20Files/classes/class_webrtcmultiplayerpeer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# WebRTCMultiplayerPeer


**Inherits:** [MultiplayerPeer](class_multiplayerpeer.md) **<** [PacketPeer](class_packetpeer.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A simple interface to create a peer-to-peer mesh network composed of [WebRTCPeerConnection](class_webrtcpeerconnection.md) that is compatible with the [MultiplayerAPI](class_multiplayerapi.md).



## Description


This class constructs a full mesh of [WebRTCPeerConnection](class_webrtcpeerconnection.md) (one connection for each peer) that can be used as a [MultiplayerAPI.multiplayer_peer](class_multiplayerapi.md).

You can add each [WebRTCPeerConnection](class_webrtcpeerconnection.md) via `add_peer()` or remove them via `remove_peer()`. Peers must be added in [WebRTCPeerConnection.STATE_NEW](class_webrtcpeerconnection.md) state to allow it to create the appropriate channels. This class will not create offers nor set descriptions, it will only poll them, and notify connections and disconnections.

When creating the peer via `create_client()` or `create_server()` the [MultiplayerPeer.is_server_relay_supported()](class_multiplayerpeer.md) method will return `true` enabling peer exchange and packet relaying when supported by the [MultiplayerAPI](class_multiplayerapi.md) implementation.

**Note:** When exporting to Android, make sure to enable the `INTERNET` permission in the Android export preset before exporting the project or using one-click deploy. Otherwise, network communication of any kind will be blocked by Android.



## Methods




```text
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`add_peer<class_WebRTCMultiplayerPeer_method_add_peer>`\ (\ peer\: :ref:`WebRTCPeerConnection<class_WebRTCPeerConnection>`, peer_id\: :ref:`int<class_int>`, unreliable_lifetime\: :ref:`int<class_int>` = 1\ ) |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`create_client<class_WebRTCMultiplayerPeer_method_create_client>`\ (\ peer_id\: :ref:`int<class_int>`, channels_config\: :ref:`Array<class_Array>` = []\ )                                                      |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`create_mesh<class_WebRTCMultiplayerPeer_method_create_mesh>`\ (\ peer_id\: :ref:`int<class_int>`, channels_config\: :ref:`Array<class_Array>` = []\ )                                                          |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`create_server<class_WebRTCMultiplayerPeer_method_create_server>`\ (\ channels_config\: :ref:`Array<class_Array>` = []\ )                                                                                       |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>`   | :ref:`get_peer<class_WebRTCMultiplayerPeer_method_get_peer>`\ (\ peer_id\: :ref:`int<class_int>`\ )                                                                                                                  |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>`   | :ref:`get_peers<class_WebRTCMultiplayerPeer_method_get_peers>`\ (\ )                                                                                                                                                 |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`               | :ref:`has_peer<class_WebRTCMultiplayerPeer_method_has_peer>`\ (\ peer_id\: :ref:`int<class_int>`\ )                                                                                                                  |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`remove_peer<class_WebRTCMultiplayerPeer_method_remove_peer>`\ (\ peer_id\: :ref:`int<class_int>`\ )                                                                                                            |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Add a new peer to the mesh with the given `peer_id`. The [WebRTCPeerConnection](class_webrtcpeerconnection.md) must be in state [WebRTCPeerConnection.STATE_NEW](class_webrtcpeerconnection.md).

Three channels will be created for reliable, unreliable, and ordered transport. The value of `unreliable_lifetime` will be passed to the `"maxPacketLifetime"` option when creating unreliable and ordered channels (see [WebRTCPeerConnection.create_data_channel()](class_webrtcpeerconnection.md)).


----




Initialize the multiplayer peer as a client with the given `peer_id` (must be between 2 and 2147483647). In this mode, you should only call `add_peer()` once and with `peer_id` of `1`. This mode enables [MultiplayerPeer.is_server_relay_supported()](class_multiplayerpeer.md), allowing the upper [MultiplayerAPI](class_multiplayerapi.md) layer to perform peer exchange and packet relaying.

You can optionally specify a `channels_config` array of [TransferMode](class_multiplayerpeer.md) which will be used to create extra channels (WebRTC only supports one transfer mode per channel).


----




Initialize the multiplayer peer as a mesh (i.e. all peers connect to each other) with the given `peer_id` (must be between 1 and 2147483647).


----




Initialize the multiplayer peer as a server (with unique ID of `1`). This mode enables [MultiplayerPeer.is_server_relay_supported()](class_multiplayerpeer.md), allowing the upper [MultiplayerAPI](class_multiplayerapi.md) layer to perform peer exchange and packet relaying.

You can optionally specify a `channels_config` array of [TransferMode](class_multiplayerpeer.md) which will be used to create extra channels (WebRTC only supports one transfer mode per channel).


----




Returns a dictionary representation of the peer with given `peer_id` with three keys. `"connection"` containing the [WebRTCPeerConnection](class_webrtcpeerconnection.md) to this peer, `"channels"` an array of three [WebRTCDataChannel](class_webrtcdatachannel.md), and `"connected"` a boolean representing if the peer connection is currently connected (all three channels are open).


----




Returns a dictionary which keys are the peer ids and values the peer representation as in `get_peer()`.


----




Returns `true` if the given `peer_id` is in the peers map (it might not be connected though).


----



|void| **remove_peer**\ (\ peer_id\: [int](class_int.md)\ ) `🔗`

Remove the peer with given `peer_id` from the mesh. If the peer was connected, and [MultiplayerPeer.peer_connected](class_multiplayerpeer.md) was emitted for it, then [MultiplayerPeer.peer_disconnected](class_multiplayerpeer.md) will be emitted.

Related: [Networking hub](../../Topic%20Hubs/Networking.md) · [Library index](../../INDEX.md) · [MultiplayerPeer](class_multiplayerpeer.md) · [PacketPeer](class_packetpeer.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [WebRTCPeerConnection](class_webrtcpeerconnection.md) · [MultiplayerAPI](class_multiplayerapi.md) · [@GlobalScope](class_@globalscope.md) · [int](class_int.md) · [Array](class_array.md) · [Dictionary](class_dictionary.md) · [bool](class_bool.md) · [WebRTCDataChannel](class_webrtcdatachannel.md)
