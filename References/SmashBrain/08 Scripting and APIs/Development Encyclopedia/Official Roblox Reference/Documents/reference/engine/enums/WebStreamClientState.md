---
title: WebStreamClientState — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/WebStreamClientState.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/WebStreamClientState.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# WebStreamClientState

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/WebStreamClientState.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

WebStreamClientState indicates the current state of a WebStreamClient object.


`WebStreamClientState` describes the lifecycle state of a
[WebStreamClient](../classes/WebStreamClient.md) connection, readable through the
[WebStreamClient.ConnectionState](../classes/WebStreamClient.md) property.

A newly created [WebStreamClient](../classes/WebStreamClient.md) begins in the `Connecting` state. On a
successful handshake the state advances to `Open`, after which messages can be
received (and sent, for WebSocket connections). The connection terminates in
either `Closed` (clean shutdown) or `Error` (unrecoverable failure). Listening
to the [WebStreamClient.Opened](../classes/WebStreamClient.md), [WebStreamClient.Closed](../classes/WebStreamClient.md), and
[WebStreamClient.Error](../classes/WebStreamClient.md) events is the recommended way to react to these
transitions.


## Items

### Connecting

The client has sent a request to connect with the server and is waiting
for a response.


**Value:** 0

### Open

The client is connected to the server, allowing for data to be streamed
between the server and client.


**Value:** 1

### Error

An unrecoverable error has occured while setting up the connection
orduring the connection lifetime, cutting off the stream.


**Value:** 2

### Closed

The connection has run to completion without issues, either closed
naturally by the server or manually by the user.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
