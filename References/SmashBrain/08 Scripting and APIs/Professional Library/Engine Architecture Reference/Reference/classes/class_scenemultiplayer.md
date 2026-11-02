---
title: "Godot 4.7 - SceneMultiplayer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "networking"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_scenemultiplayer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_scenemultiplayer.rst) · [Unmodified local source](../../Source%20Files/classes/class_scenemultiplayer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SceneMultiplayer


**Inherits:** [MultiplayerAPI](class_multiplayerapi.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

High-level multiplayer API implementation.



## Description


This class is the default implementation of [MultiplayerAPI](class_multiplayerapi.md), used to provide multiplayer functionalities in Godot Engine.

This implementation supports RPCs via [Node.rpc()](class_node.md) and [Node.rpc_id()](class_node.md) and requires [MultiplayerAPI.rpc()](class_multiplayerapi.md) to be passed a [Node](class_node.md) (it will fail for other object types).

This implementation additionally provide [SceneTree](class_scenetree.md) replication via the [MultiplayerSpawner](class_multiplayerspawner.md) and [MultiplayerSynchronizer](class_multiplayersynchronizer.md) nodes, and the [SceneReplicationConfig](class_scenereplicationconfig.md) resource.

**Note:** The high-level multiplayer API protocol is an implementation detail and isn't meant to be used by non-Godot servers. It may change without notice.

**Note:** When exporting to Android, make sure to enable the `INTERNET` permission in the Android export preset before exporting the project or using one-click deploy. Otherwise, network communication of any kind will be blocked by Android.



## Properties




```text
+---------------------------------+---------------------------------------------------------------------------------------+------------------+
| :ref:`bool<class_bool>`         | :ref:`allow_object_decoding<class_SceneMultiplayer_property_allow_object_decoding>`   | ``false``        |
+---------------------------------+---------------------------------------------------------------------------------------+------------------+
| :ref:`Callable<class_Callable>` | :ref:`auth_callback<class_SceneMultiplayer_property_auth_callback>`                   | ``Callable()``   |
+---------------------------------+---------------------------------------------------------------------------------------+------------------+
| :ref:`float<class_float>`       | :ref:`auth_timeout<class_SceneMultiplayer_property_auth_timeout>`                     | ``3.0``          |
+---------------------------------+---------------------------------------------------------------------------------------+------------------+
| :ref:`int<class_int>`           | :ref:`max_delta_packet_size<class_SceneMultiplayer_property_max_delta_packet_size>`   | ``65535``        |
+---------------------------------+---------------------------------------------------------------------------------------+------------------+
| :ref:`int<class_int>`           | :ref:`max_sync_packet_size<class_SceneMultiplayer_property_max_sync_packet_size>`     | ``1350``         |
+---------------------------------+---------------------------------------------------------------------------------------+------------------+
| :ref:`bool<class_bool>`         | :ref:`refuse_new_connections<class_SceneMultiplayer_property_refuse_new_connections>` | ``false``        |
+---------------------------------+---------------------------------------------------------------------------------------+------------------+
| :ref:`NodePath<class_NodePath>` | :ref:`root_path<class_SceneMultiplayer_property_root_path>`                           | ``NodePath("")`` |
+---------------------------------+---------------------------------------------------------------------------------------+------------------+
| :ref:`bool<class_bool>`         | :ref:`server_relay<class_SceneMultiplayer_property_server_relay>`                     | ``true``         |
+---------------------------------+---------------------------------------------------------------------------------------+------------------+
```




## Methods




```text
+-------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                          | :ref:`clear<class_SceneMultiplayer_method_clear>`\ (\ )                                                                                                                                                                                                          |
+-------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`           | :ref:`complete_auth<class_SceneMultiplayer_method_complete_auth>`\ (\ id\: :ref:`int<class_int>`\ )                                                                                                                                                              |
+-------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                          | :ref:`disconnect_peer<class_SceneMultiplayer_method_disconnect_peer>`\ (\ id\: :ref:`int<class_int>`\ )                                                                                                                                                          |
+-------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedInt32Array<class_PackedInt32Array>` | :ref:`get_authenticating_peers<class_SceneMultiplayer_method_get_authenticating_peers>`\ (\ )                                                                                                                                                                    |
+-------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`           | :ref:`send_auth<class_SceneMultiplayer_method_send_auth>`\ (\ id\: :ref:`int<class_int>`, data\: :ref:`PackedByteArray<class_PackedByteArray>`\ )                                                                                                                |
+-------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`           | :ref:`send_bytes<class_SceneMultiplayer_method_send_bytes>`\ (\ bytes\: :ref:`PackedByteArray<class_PackedByteArray>`, id\: :ref:`int<class_int>` = 0, mode\: :ref:`TransferMode<enum_MultiplayerPeer_TransferMode>` = 2, channel\: :ref:`int<class_int>` = 0\ ) |
+-------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**peer_authenticating**\ (\ id\: [int](class_int.md)\ ) `🔗`

Emitted when this MultiplayerAPI's [MultiplayerAPI.multiplayer_peer](class_multiplayerapi.md) connects to a new peer and a valid `auth_callback` is set. In this case, the [MultiplayerAPI.peer_connected](class_multiplayerapi.md) will not be emitted until `complete_auth()` is called with given peer `id`. While in this state, the peer will not be included in the list returned by [MultiplayerAPI.get_peers()](class_multiplayerapi.md) (but in the one returned by `get_authenticating_peers()`), and only authentication data will be sent or received. See `send_auth()` for sending authentication data.


----



**peer_authentication_failed**\ (\ id\: [int](class_int.md)\ ) `🔗`

Emitted when this MultiplayerAPI's [MultiplayerAPI.multiplayer_peer](class_multiplayerapi.md) disconnects from a peer for which authentication had not yet completed. See `peer_authenticating`.


----



**peer_packet**\ (\ id\: [int](class_int.md), packet\: [PackedByteArray](class_packedbytearray.md)\ ) `🔗`

Emitted when this MultiplayerAPI's [MultiplayerAPI.multiplayer_peer](class_multiplayerapi.md) receives a `packet` with custom data (see `send_bytes()`). ID is the peer ID of the peer that sent the packet.


----



## Property Descriptions






- |void| **set_allow_object_decoding**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_object_decoding_allowed**\ (\ )

If `true`, the MultiplayerAPI will allow encoding and decoding of object during RPCs.

**Warning:** Deserialized objects can contain code which gets executed. Do not use this option if the serialized object comes from untrusted sources to avoid potential security threat such as remote code execution.


----





- |void| **set_auth_callback**\ (\ value\: [Callable](class_callable.md)\ )
- [Callable](class_callable.md) **get_auth_callback**\ (\ )

The callback to execute when receiving authentication data sent via `send_auth()`. If the [Callable](class_callable.md) is empty (default), peers will be automatically accepted as soon as they connect.


----





- |void| **set_auth_timeout**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_auth_timeout**\ (\ )

If set to a value greater than `0.0`, the maximum duration in seconds peers can stay in the authenticating state, after which the authentication will automatically fail. See the `peer_authenticating` and `peer_authentication_failed` signals.


----





- |void| **set_max_delta_packet_size**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_max_delta_packet_size**\ (\ )

Maximum size of each delta packet. Higher values increase the chance of receiving full updates in a single frame, but also the chance of causing networking congestion (higher latency, disconnections). See [MultiplayerSynchronizer](class_multiplayersynchronizer.md).


----





- |void| **set_max_sync_packet_size**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_max_sync_packet_size**\ (\ )

Maximum size of each synchronization packet. Higher values increase the chance of receiving full updates in a single frame, but also the chance of packet loss. See [MultiplayerSynchronizer](class_multiplayersynchronizer.md).


----





- |void| **set_refuse_new_connections**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_refusing_new_connections**\ (\ )

If `true`, the MultiplayerAPI's [MultiplayerAPI.multiplayer_peer](class_multiplayerapi.md) refuses new incoming connections.


----





- |void| **set_root_path**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_root_path**\ (\ )

The root path to use for RPCs and replication. Instead of an absolute path, a relative path will be used to find the node upon which the RPC should be executed.

This effectively allows to have different branches of the scene tree to be managed by different MultiplayerAPI, allowing for example to run both client and server in the same scene.


----





- |void| **set_server_relay_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_server_relay_enabled**\ (\ )

Enable or disable the server feature that notifies clients of other peers' connection/disconnection, and relays messages between them. When this option is `false`, clients won't be automatically notified of other peers and won't be able to send them packets through the server.

**Note:** Changing this option while other peers are connected may lead to unexpected behaviors.

**Note:** Support for this feature may depend on the current [MultiplayerPeer](class_multiplayerpeer.md) configuration. See [MultiplayerPeer.is_server_relay_supported()](class_multiplayerpeer.md).


----



## Method Descriptions




|void| **clear**\ (\ ) `🔗`

Clears the current SceneMultiplayer network state (you shouldn't call this unless you know what you are doing).


----




Mark the authentication step as completed for the remote peer identified by `id`. The [MultiplayerAPI.peer_connected](class_multiplayerapi.md) signal will be emitted for this peer once the remote side also completes the authentication. No further authentication messages are expected to be received from this peer.

If a peer disconnects before completing authentication, either due to a network issue, the `auth_timeout` expiring, or manually calling `disconnect_peer()`, the `peer_authentication_failed` signal will be emitted instead of [MultiplayerAPI.peer_disconnected](class_multiplayerapi.md).


----



|void| **disconnect_peer**\ (\ id\: [int](class_int.md)\ ) `🔗`

Disconnects the peer identified by `id`, removing it from the list of connected peers, and closing the underlying connection with it.


----




Returns the IDs of the peers currently trying to authenticate with this [MultiplayerAPI](class_multiplayerapi.md).


----




Sends the specified `data` to the remote peer identified by `id` as part of an authentication message. This can be used to authenticate peers, and control when [MultiplayerAPI.peer_connected](class_multiplayerapi.md) is emitted (and the remote peer accepted as one of the connected peers).


----




Sends the given raw `bytes` to a specific peer identified by `id` (see [MultiplayerPeer.set_target_peer()](class_multiplayerpeer.md)). Default ID is `0`, i.e. broadcast to all peers.

Related: [Networking hub](../../Topic%20Hubs/Networking.md) · [Library index](../../INDEX.md) · [MultiplayerAPI](class_multiplayerapi.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Node](class_node.md) · [SceneTree](class_scenetree.md) · [MultiplayerSpawner](class_multiplayerspawner.md) · [MultiplayerSynchronizer](class_multiplayersynchronizer.md) · [SceneReplicationConfig](class_scenereplicationconfig.md) · [bool](class_bool.md) · [Callable](class_callable.md) · [float](class_float.md) · [int](class_int.md) · [NodePath](class_nodepath.md) · [@GlobalScope](class_@globalscope.md) · [PackedInt32Array](class_packedint32array.md) · [PackedByteArray](class_packedbytearray.md) · [MultiplayerPeer](class_multiplayerpeer.md)
