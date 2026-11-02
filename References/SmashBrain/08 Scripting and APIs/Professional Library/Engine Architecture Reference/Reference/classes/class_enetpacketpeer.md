---
title: "Godot 4.7 - ENetPacketPeer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "networking"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_enetpacketpeer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_enetpacketpeer.rst) · [Unmodified local source](../../Source%20Files/classes/class_enetpacketpeer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ENetPacketPeer


**Inherits:** [PacketPeer](class_packetpeer.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A wrapper class for an [ENetPeer](http://enet.bespin.org/group__peer.html).



## Description


A PacketPeer implementation representing a peer of an [ENetConnection](class_enetconnection.md).

This class cannot be instantiated directly but can be retrieved during [ENetConnection.service()](class_enetconnection.md) or via [ENetConnection.get_peers()](class_enetconnection.md).

**Note:** When exporting to Android, make sure to enable the `INTERNET` permission in the Android export preset before exporting the project or using one-click deploy. Otherwise, network communication of any kind will be blocked by Android.



## Tutorials


- [API documentation on the ENet website](http://enet.bespin.org/usergroup0.html)



## Methods




```text
+-------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                           | :ref:`get_channels<class_ENetPacketPeer_method_get_channels>`\ (\ ) |const|                                                                                                                   |
+-------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                           | :ref:`get_packet_flags<class_ENetPacketPeer_method_get_packet_flags>`\ (\ ) |const|                                                                                                           |
+-------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                     | :ref:`get_remote_address<class_ENetPacketPeer_method_get_remote_address>`\ (\ ) |const|                                                                                                       |
+-------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                           | :ref:`get_remote_port<class_ENetPacketPeer_method_get_remote_port>`\ (\ ) |const|                                                                                                             |
+-------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PeerState<enum_ENetPacketPeer_PeerState>` | :ref:`get_state<class_ENetPacketPeer_method_get_state>`\ (\ ) |const|                                                                                                                         |
+-------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                       | :ref:`get_statistic<class_ENetPacketPeer_method_get_statistic>`\ (\ statistic\: :ref:`PeerStatistic<enum_ENetPacketPeer_PeerStatistic>`\ )                                                    |
+-------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                         | :ref:`is_active<class_ENetPacketPeer_method_is_active>`\ (\ ) |const|                                                                                                                         |
+-------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                          | :ref:`peer_disconnect<class_ENetPacketPeer_method_peer_disconnect>`\ (\ data\: :ref:`int<class_int>` = 0\ )                                                                                   |
+-------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                          | :ref:`peer_disconnect_later<class_ENetPacketPeer_method_peer_disconnect_later>`\ (\ data\: :ref:`int<class_int>` = 0\ )                                                                       |
+-------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                          | :ref:`peer_disconnect_now<class_ENetPacketPeer_method_peer_disconnect_now>`\ (\ data\: :ref:`int<class_int>` = 0\ )                                                                           |
+-------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                          | :ref:`ping<class_ENetPacketPeer_method_ping>`\ (\ )                                                                                                                                           |
+-------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                          | :ref:`ping_interval<class_ENetPacketPeer_method_ping_interval>`\ (\ ping_interval\: :ref:`int<class_int>`\ )                                                                                  |
+-------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                          | :ref:`reset<class_ENetPacketPeer_method_reset>`\ (\ )                                                                                                                                         |
+-------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`           | :ref:`send<class_ENetPacketPeer_method_send>`\ (\ channel\: :ref:`int<class_int>`, packet\: :ref:`PackedByteArray<class_PackedByteArray>`, flags\: :ref:`int<class_int>`\ )                   |
+-------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                          | :ref:`set_timeout<class_ENetPacketPeer_method_set_timeout>`\ (\ timeout\: :ref:`int<class_int>`, timeout_min\: :ref:`int<class_int>`, timeout_max\: :ref:`int<class_int>`\ )                  |
+-------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                          | :ref:`throttle_configure<class_ENetPacketPeer_method_throttle_configure>`\ (\ interval\: :ref:`int<class_int>`, acceleration\: :ref:`int<class_int>`, deceleration\: :ref:`int<class_int>`\ ) |
+-------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **PeerState**: `🔗`




The peer is disconnected.




The peer is currently attempting to connect.




The peer has acknowledged the connection request.




The peer is currently connecting.




The peer has successfully connected, but is not ready to communicate with yet (`STATE_CONNECTED`).




The peer is currently connected and ready to communicate with.




The peer is expected to disconnect after it has no more outgoing packets to send.




The peer is currently disconnecting.




The peer has acknowledged the disconnection request.




The peer has lost connection, but is not considered truly disconnected (as the peer didn't acknowledge the disconnection request).


----



enum **PeerStatistic**: `🔗`




Mean packet loss of reliable packets as a ratio with respect to the `PACKET_LOSS_SCALE`.




Packet loss variance.




The time at which packet loss statistics were last updated (in milliseconds since the connection started). The interval for packet loss statistics updates is 10 seconds, and at least one packet must have been sent since the last statistics update.




Mean packet round trip time for reliable packets.




Variance of the mean round trip time.




Last recorded round trip time for a reliable packet.




Variance of the last trip time recorded.




The peer's current throttle status.




The maximum number of unreliable packets that should not be dropped. This value is always greater than or equal to `1`. The initial value is equal to `PACKET_THROTTLE_SCALE`.




Internal value used to increment the packet throttle counter. The value is hardcoded to `7` and cannot be changed. You probably want to look at `PEER_PACKET_THROTTLE_ACCELERATION` instead.




The time at which throttle statistics were last updated (in milliseconds since the connection started). The interval for throttle statistics updates is `PEER_PACKET_THROTTLE_INTERVAL`.




The throttle's acceleration factor. Higher values will make ENet adapt to fluctuating network conditions faster, causing unrelaible packets to be sent *more* often. The default value is `2`.




The throttle's deceleration factor. Higher values will make ENet adapt to fluctuating network conditions faster, causing unrelaible packets to be sent *less* often. The default value is `2`.




The interval over which the lowest mean round trip time should be measured for use by the throttle mechanism (in milliseconds). The default value is `5000`.


----



## Constants




**PACKET_LOSS_SCALE** = `65536` `🔗`

The reference scale for packet loss. See `get_statistic()` and `PEER_PACKET_LOSS`.



**PACKET_THROTTLE_SCALE** = `32` `🔗`

The reference value for throttle configuration. The default value is `32`. See `throttle_configure()`.



**FLAG_RELIABLE** = `1` `🔗`

Mark the packet to be sent as reliable.



**FLAG_UNSEQUENCED** = `2` `🔗`

Mark the packet to be sent unsequenced (unreliable).



**FLAG_UNRELIABLE_FRAGMENT** = `8` `🔗`

Mark the packet to be sent unreliable even if the packet is too big and needs fragmentation (increasing the chance of it being dropped).


----



## Method Descriptions





Returns the number of channels allocated for communication with peer.


----




Returns the ENet flags of the next packet in the received queue. See `FLAG_*` constants for available packet flags. Note that not all flags are replicated from the sending peer to the receiving peer.


----




Returns the IP address of this peer.


----




Returns the remote port of this peer.


----




Returns the current peer state.


----




Returns the requested `statistic` for this peer.


----




Returns `true` if the peer is currently active (i.e. the associated [ENetConnection](class_enetconnection.md) is still valid).


----



|void| **peer_disconnect**\ (\ data\: [int](class_int.md) = 0\ ) `🔗`

Request a disconnection from a peer. An [ENetConnection.EVENT_DISCONNECT](class_enetconnection.md) will be generated during [ENetConnection.service()](class_enetconnection.md) once the disconnection is complete.


----



|void| **peer_disconnect_later**\ (\ data\: [int](class_int.md) = 0\ ) `🔗`

Request a disconnection from a peer, but only after all queued outgoing packets are sent. An [ENetConnection.EVENT_DISCONNECT](class_enetconnection.md) will be generated during [ENetConnection.service()](class_enetconnection.md) once the disconnection is complete.


----



|void| **peer_disconnect_now**\ (\ data\: [int](class_int.md) = 0\ ) `🔗`

Force an immediate disconnection from a peer. No [ENetConnection.EVENT_DISCONNECT](class_enetconnection.md) will be generated. The foreign peer is not guaranteed to receive the disconnect notification, and is reset immediately upon return from this function.


----



|void| **ping**\ (\ ) `🔗`

Sends a ping request to a peer. ENet automatically pings all connected peers at regular intervals, however, this function may be called to ensure more frequent ping requests.


----



|void| **ping_interval**\ (\ ping_interval\: [int](class_int.md)\ ) `🔗`

Sets the `ping_interval` in milliseconds at which pings will be sent to a peer. Pings are used both to monitor the liveness of the connection and also to dynamically adjust the throttle during periods of low traffic so that the throttle has reasonable responsiveness during traffic spikes. The default ping interval is `500` milliseconds.


----



|void| **reset**\ (\ ) `🔗`

Forcefully disconnects a peer. The foreign host represented by the peer is not notified of the disconnection and will timeout on its connection to the local host.


----




Queues a `packet` to be sent over the specified `channel`. See `FLAG_*` constants for available packet flags.


----



|void| **set_timeout**\ (\ timeout\: [int](class_int.md), timeout_min\: [int](class_int.md), timeout_max\: [int](class_int.md)\ ) `🔗`

Sets the timeout parameters for a peer. The timeout parameters control how and when a peer will timeout from a failure to acknowledge reliable traffic. Timeout values are expressed in milliseconds.

The `timeout` is a factor that, multiplied by a value based on the average round trip time, will determine the timeout limit for a reliable packet. When that limit is reached, the timeout will be doubled, and the peer will be disconnected if that limit has reached `timeout_min`. The `timeout_max` parameter, on the other hand, defines a fixed timeout for which any packet must be acknowledged or the peer will be dropped.


----



|void| **throttle_configure**\ (\ interval\: [int](class_int.md), acceleration\: [int](class_int.md), deceleration\: [int](class_int.md)\ ) `🔗`

Configures throttle parameter for a peer.

Unreliable packets are dropped by ENet in response to the varying conditions of the Internet connection to the peer. The throttle represents a probability that an unreliable packet should not be dropped and thus sent by ENet to the peer. By measuring fluctuations in round trip times of reliable packets over the specified `interval`, ENet will either increase the probability by the amount specified in the `acceleration` parameter, or decrease it by the amount specified in the `deceleration` parameter (both are ratios to `PACKET_THROTTLE_SCALE`).

When the throttle has a value of `PACKET_THROTTLE_SCALE`, no unreliable packets are dropped by ENet, and so 100% of all unreliable packets will be sent.

When the throttle has a value of `0`, all unreliable packets are dropped by ENet, and so 0% of all unreliable packets will be sent.

Intermediate values for the throttle represent intermediate probabilities between 0% and 100% of unreliable packets being sent. The bandwidth limits of the local and foreign hosts are taken into account to determine a sensible limit for the throttle probability above which it should not raise even in the best of conditions.

Related: [Networking hub](../../Topic%20Hubs/Networking.md) · [Library index](../../INDEX.md) · [PacketPeer](class_packetpeer.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [ENetConnection](class_enetconnection.md) · [int](class_int.md) · [String](class_string.md) · [float](class_float.md) · [bool](class_bool.md) · [@GlobalScope](class_@globalscope.md) · [PackedByteArray](class_packedbytearray.md)
