---
title: "Godot 4.7 - PacketPeerDTLS"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "networking"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_packetpeerdtls.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_packetpeerdtls.rst) · [Unmodified local source](../../Source%20Files/classes/class_packetpeerdtls.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# PacketPeerDTLS


**Inherits:** [PacketPeer](class_packetpeer.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

DTLS packet peer.



## Description


This class represents a DTLS peer connection. It can be used to connect to a DTLS server, and is returned by [DTLSServer.take_connection()](class_dtlsserver.md).

**Note:** When exporting to Android, make sure to enable the `INTERNET` permission in the Android export preset before exporting the project or using one-click deploy. Otherwise, network communication of any kind will be blocked by Android.

**Warning:** TLS certificate revocation and certificate pinning are currently not supported. Revoked certificates are accepted as long as they are otherwise valid. If this is a concern, you may want to use automatically managed certificates with a short validity period.



## Methods




```text
+-------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`     | :ref:`connect_to_peer<class_PacketPeerDTLS_method_connect_to_peer>`\ (\ packet_peer\: :ref:`PacketPeerUDP<class_PacketPeerUDP>`, hostname\: :ref:`String<class_String>`, client_options\: :ref:`TLSOptions<class_TLSOptions>` = null\ ) |
+-------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                    | :ref:`disconnect_from_peer<class_PacketPeerDTLS_method_disconnect_from_peer>`\ (\ )                                                                                                                                                     |
+-------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Status<enum_PacketPeerDTLS_Status>` | :ref:`get_status<class_PacketPeerDTLS_method_get_status>`\ (\ ) |const|                                                                                                                                                                 |
+-------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                    | :ref:`poll<class_PacketPeerDTLS_method_poll>`\ (\ )                                                                                                                                                                                     |
+-------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **Status**: `🔗`




A status representing a **PacketPeerDTLS** that is disconnected.




A status representing a **PacketPeerDTLS** that is currently performing the handshake with a remote peer.




A status representing a **PacketPeerDTLS** that is connected to a remote peer.




A status representing a **PacketPeerDTLS** in a generic error state.




An error status that shows a mismatch in the DTLS certificate domain presented by the host and the domain requested for validation.


----



## Method Descriptions





Connects a `packet_peer` beginning the DTLS handshake using the underlying [PacketPeerUDP](class_packetpeerudp.md) which must be connected (see [PacketPeerUDP.connect_to_host()](class_packetpeerudp.md)). You can optionally specify the `client_options` to be used while verifying the TLS connections. See [TLSOptions.client()](class_tlsoptions.md) and [TLSOptions.client_unsafe()](class_tlsoptions.md).


----



|void| **disconnect_from_peer**\ (\ ) `🔗`

Disconnects this peer, terminating the DTLS session.


----




Returns the status of the connection.


----



|void| **poll**\ (\ ) `🔗`

Poll the connection to check for incoming packets. Call this frequently to update the status and keep the connection working.

Related: [Networking hub](../../Topic%20Hubs/Networking.md) · [Library index](../../INDEX.md) · [PacketPeer](class_packetpeer.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [DTLSServer](class_dtlsserver.md) · [@GlobalScope](class_@globalscope.md) · [PacketPeerUDP](class_packetpeerudp.md) · [String](class_string.md) · [TLSOptions](class_tlsoptions.md)
