---
title: BaseRemoteEvent — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BaseRemoteEvent.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BaseRemoteEvent.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BaseRemoteEvent

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BaseRemoteEvent.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Abstract base class inherited by [RemoteEvent](RemoteEvent.md) and
[UnreliableRemoteEvent](UnreliableRemoteEvent.md) for asynchronous, one-way communication across
the client-server boundary.


Abstract base class inherited by [RemoteEvent](RemoteEvent.md) and
[UnreliableRemoteEvent](UnreliableRemoteEvent.md). It defines shared behavior for asynchronous,
one-way communication across the
[client-server](../../../projects/client-server.md) boundary without yielding
for a response — from a client to the server, from the server to a specific
client, or from the server to all clients.

This class isn't creatable. Use [RemoteEvent](RemoteEvent.md) for reliable, ordered
delivery, or [UnreliableRemoteEvent](UnreliableRemoteEvent.md) when reduced latency and network
traffic matter more than guaranteed delivery. Fire and receive APIs
(`FireServer`, `FireClient`, `FireAllClients`, `OnServerEvent`,
`OnClientEvent`) are defined on those subclasses. If you need a return value,
use a [RemoteFunction](RemoteFunction.md) instead.


**Inherits:** [Instance](Instance.md)

**Descendants:** [RemoteEvent](RemoteEvent.md), [UnreliableRemoteEvent](UnreliableRemoteEvent.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
