---
title: NetworkServer — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/NetworkServer.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkServer.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# NetworkServer

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkServer.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A server-side service that manages all [NetworkReplicator](NetworkReplicator.md) instances and
handles incoming client connections.


The [NetworkServer](NetworkServer.md) stores all the [NetworkReplicator](NetworkReplicator.md) in the game
and handles all connections. [NetworkPeer:SetOutgoingKBPSLimit()](NetworkPeer.md) can be
used to imitate latency while using Start Server.


**Inherits:** [NetworkPeer](NetworkPeer.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Methods

### NetworkServer:EncryptStringForPlayerId

Encrypts a string with the session key of the connection belonging to the
player with the given `playerId`, returning the ciphertext.


Encrypts `toEncrypt` using the per-session encryption key of the connected
player whose [Player.UserId](Player.md) equals `playerId`, then returns the
ciphertext. Only that player's client can decrypt the result.

This supports the encrypted-assets workflow: the server session-encrypts
an asset encryption key for a single player, and that client decrypts and
registers it through
[ContentProvider:RegisterSessionEncryptedAsset()](ContentProvider.md) (or
[ContentProvider:RegisterDefaultSessionKey()](https://create.roblox.com/docs/reference/engine/classes/ContentProvider.md%29), so the raw key is
never transmitted in plain text.

Returns an empty string when no player with the given `playerId` is
currently connected.


**Parameters**

- toEncrypt (`string`): The plain text string to encrypt, typically an asset encryption key.


- playerId (`int64`): The [Player.UserId](Player.md) of the connected player whose session key is
used to encrypt the string.


**Returns**

- result (`string`): The session-encrypted string, or an empty string if no player with the
given `playerId` is currently connected.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Network"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#networkserver) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
