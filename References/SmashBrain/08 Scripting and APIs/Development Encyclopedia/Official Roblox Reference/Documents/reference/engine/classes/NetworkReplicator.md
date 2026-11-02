---
title: NetworkReplicator — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/NetworkReplicator.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkReplicator.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# NetworkReplicator

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkReplicator.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An object which handles the replication of other objects either from the
server to the client, or from the client to the server.


Each `NetworkReplicator` corresponds to a single network connection between
two peers and serializes, transmits, receives, and applies the stream of data
model changes (new instances, property and attribute changes, event
invocations, and instance removals) that keeps those peers in sync. It is the
base class for the two concrete replicators: a [ServerReplicator](ServerReplicator.md) runs
on the server and replicates between the server and the connected client,
while a [ClientReplicator](ClientReplicator.md) runs on a client and replicates between that
client and the server. A `NetworkReplicator` is created and managed by the
engine automatically as clients connect and disconnect, and is not
instantiated or manipulated by creator scripts.


**Inherits:** [Instance](Instance.md)

**Descendants:** [ClientReplicator](ClientReplicator.md), [ServerReplicator](ServerReplicator.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Methods

### NetworkReplicator:GetPlayer

Returns the player that is connected to the NetworkReplicator.


Returns the [Player](Player.md) associated with the connection that this
`NetworkReplicator` serves. On a [ServerReplicator](ServerReplicator.md), this is the
remote client's player; on a [ClientReplicator](ClientReplicator.md) it is the local
player. Returns `nil` if the replicator has no target player, such as
before the connection has been assigned a player or after it has been torn
down.


**Returns**

- result (`Instance`): The [Player](Player.md) associated with this `NetworkReplicator`
connection, or `nil` if the replicator has no target player.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Network", "Players"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#networkreplicator) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
