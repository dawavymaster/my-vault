---
title: NetworkClient — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/NetworkClient.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkClient.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# NetworkClient

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkClient.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A service that manages a network connection's properties server.


This service is responsible for connecting a client to a server.


**Inherits:** [NetworkPeer](NetworkPeer.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Events

### NetworkClient.ConnectionAccepted

Fired when the client successfully connects to a server. Returns a string
showing the server's IP and port, and the client's
[ClientReplicator](ClientReplicator.md).


Fired when the client successfully connects to a server. Returns a string
showing the server's IP and Port, and the client's
[ClientReplicator](ClientReplicator.md).


**Parameters**

- peer (`string`): The server's IP and port.


- replicator (`Instance`): The client's [ClientReplicator](ClientReplicator.md).


**Security:** None

**Capabilities:** ["Network"]

### NetworkClient.ConnectionFailed

Fired if the client fails to connect to the server.


Fired if the client fails to connect to the server.


**Parameters**

- peer (`string`): The server's IP and port.


- code (`int`): The error code representing why the client failed to connect.


**Security:** None

**Capabilities:** ["Network"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#networkclient) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
