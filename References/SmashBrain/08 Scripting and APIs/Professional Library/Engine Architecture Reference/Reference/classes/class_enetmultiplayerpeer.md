---
title: "Godot 4.7 - ENetMultiplayerPeer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "networking"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_enetmultiplayerpeer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_enetmultiplayerpeer.rst) · [Unmodified local source](../../Source%20Files/classes/class_enetmultiplayerpeer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ENetMultiplayerPeer


**Inherits:** [MultiplayerPeer](class_multiplayerpeer.md) **<** [PacketPeer](class_packetpeer.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A MultiplayerPeer implementation using the [ENet](http://enet.bespin.org/index.html) library.



## Description


A MultiplayerPeer implementation that should be passed to [MultiplayerAPI.multiplayer_peer](class_multiplayerapi.md) after being initialized as either a client, server, or mesh. Events can then be handled by connecting to [MultiplayerAPI](class_multiplayerapi.md) signals. See [ENetConnection](class_enetconnection.md) for more information on the ENet library wrapper.

**Note:** ENet only uses UDP, not TCP. When forwarding the server port to make your server accessible on the public Internet, you only need to forward the server port in UDP. You can use the [UPNP](class_upnp.md) class to try to forward the server port automatically when starting the server.



## Tutorials


- [High-level multiplayer](../tutorials/networking/high_level_multiplayer.md)

- [API documentation on the ENet website](http://enet.bespin.org/usergroup0.html)



## Properties




```text
+---------------------------------------------+------------------------------------------------------+
| :ref:`ENetConnection<class_ENetConnection>` | :ref:`host<class_ENetMultiplayerPeer_property_host>` |
+---------------------------------------------+------------------------------------------------------+
```




## Methods




```text
+---------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`       | :ref:`add_mesh_peer<class_ENetMultiplayerPeer_method_add_mesh_peer>`\ (\ peer_id\: :ref:`int<class_int>`, host\: :ref:`ENetConnection<class_ENetConnection>`\ )                                                                                                                                                         |
+---------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`       | :ref:`create_client<class_ENetMultiplayerPeer_method_create_client>`\ (\ address\: :ref:`String<class_String>`, port\: :ref:`int<class_int>`, channel_count\: :ref:`int<class_int>` = 0, in_bandwidth\: :ref:`int<class_int>` = 0, out_bandwidth\: :ref:`int<class_int>` = 0, local_port\: :ref:`int<class_int>` = 0\ ) |
+---------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`       | :ref:`create_mesh<class_ENetMultiplayerPeer_method_create_mesh>`\ (\ unique_id\: :ref:`int<class_int>`\ )                                                                                                                                                                                                               |
+---------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`       | :ref:`create_server<class_ENetMultiplayerPeer_method_create_server>`\ (\ port\: :ref:`int<class_int>`, max_clients\: :ref:`int<class_int>` = 32, max_channels\: :ref:`int<class_int>` = 0, in_bandwidth\: :ref:`int<class_int>` = 0, out_bandwidth\: :ref:`int<class_int>` = 0\ )                                       |
+---------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`ENetPacketPeer<class_ENetPacketPeer>` | :ref:`get_peer<class_ENetMultiplayerPeer_method_get_peer>`\ (\ id\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                                                                                    |
+---------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                      | :ref:`set_bind_ip<class_ENetMultiplayerPeer_method_set_bind_ip>`\ (\ ip\: :ref:`String<class_String>`\ )                                                                                                                                                                                                                |
+---------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- [ENetConnection](class_enetconnection.md) **get_host**\ (\ )

The underlying [ENetConnection](class_enetconnection.md) created after `create_client()` and `create_server()`.


----



## Method Descriptions





Add a new remote peer with the given `peer_id` connected to the given `host`.

**Note:** The `host` must have exactly one peer in the [ENetPacketPeer.STATE_CONNECTED](class_enetpacketpeer.md) state.


----




Create client that connects to a server at `address` using specified `port`. The given address needs to be either a fully qualified domain name (e.g. `"www.example.com"`) or an IP address in IPv4 or IPv6 format (e.g. `"192.168.1.1"`). The `port` is the port the server is listening on. The `channel_count` parameter can be used to specify the number of ENet channels allocated for the connection. The `in_bandwidth` and `out_bandwidth` parameters can be used to limit the incoming and outgoing bandwidth to the given number of bytes per second. The default of 0 means unlimited bandwidth. Note that ENet will strategically drop packets on specific sides of a connection between peers to ensure the peer's bandwidth is not overwhelmed. The bandwidth parameters also determine the window size of a connection which limits the amount of reliable packets that may be in transit at any given time. Returns [@GlobalScope.OK](class_@globalscope.md) if a client was created, [@GlobalScope.ERR_ALREADY_IN_USE](class_@globalscope.md) if this ENetMultiplayerPeer instance already has an open connection (in which case you need to call [MultiplayerPeer.close()](class_multiplayerpeer.md) first) or [@GlobalScope.ERR_CANT_CREATE](class_@globalscope.md) if the client could not be created. If `local_port` is specified, the client will also listen to the given port; this is useful for some NAT traversal techniques.


----




Initialize this [MultiplayerPeer](class_multiplayerpeer.md) in mesh mode. The provided `unique_id` will be used as the local peer network unique ID once assigned as the [MultiplayerAPI.multiplayer_peer](class_multiplayerapi.md). In the mesh configuration you will need to set up each new peer manually using [ENetConnection](class_enetconnection.md) before calling `add_mesh_peer()`. While this technique is more advanced, it allows for better control over the connection process (e.g. when dealing with NAT punch-through) and for better distribution of the network load (which would otherwise be more taxing on the server).


----




Create server that listens to connections via `port`. The port needs to be an available, unused port between 0 and 65535. Note that ports below 1024 are privileged and may require elevated permissions depending on the platform. To change the interface the server listens on, use `set_bind_ip()`. The default IP is the wildcard `"*"`, which listens on all available interfaces. `max_clients` is the maximum number of clients that are allowed at once, any number up to 4095 may be used, although the achievable number of simultaneous clients may be far lower and depends on the application. For additional details on the bandwidth parameters, see `create_client()`. Returns [@GlobalScope.OK](class_@globalscope.md) if a server was created, [@GlobalScope.ERR_ALREADY_IN_USE](class_@globalscope.md) if this ENetMultiplayerPeer instance already has an open connection (in which case you need to call [MultiplayerPeer.close()](class_multiplayerpeer.md) first) or [@GlobalScope.ERR_CANT_CREATE](class_@globalscope.md) if the server could not be created.


----




Returns the [ENetPacketPeer](class_enetpacketpeer.md) associated to the given `id`.


----



|void| **set_bind_ip**\ (\ ip\: [String](class_string.md)\ ) `🔗`

The IP used when creating a server. This is set to the wildcard `"*"` by default, which binds to all available interfaces. The given IP needs to be in IPv4 or IPv6 address format, for example: `"192.168.1.1"`.

Related: [Networking hub](../../Topic%20Hubs/Networking.md) · [Library index](../../INDEX.md) · [MultiplayerPeer](class_multiplayerpeer.md) · [PacketPeer](class_packetpeer.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [MultiplayerAPI](class_multiplayerapi.md) · [ENetConnection](class_enetconnection.md) · [UPNP](class_upnp.md) · [@GlobalScope](class_@globalscope.md) · [int](class_int.md) · [String](class_string.md) · [ENetPacketPeer](class_enetpacketpeer.md) · [High-level multiplayer](../tutorials/networking/high_level_multiplayer.md)
