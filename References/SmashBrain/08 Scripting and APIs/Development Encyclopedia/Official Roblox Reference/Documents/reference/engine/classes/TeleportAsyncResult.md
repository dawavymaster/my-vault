---
title: TeleportAsyncResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TeleportAsyncResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportAsyncResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TeleportAsyncResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportAsyncResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The return structure of the `TeleportAsync` function call.


This class is an instance that is returned by the `TeleportAsync` function
with information about the teleport.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### TeleportAsyncResult.PrivateServerId

The private server ID of the reserved server that the players are being
teleported to.


The private server ID of the reserved server that the players are being
teleported to. This field is populated only if the teleport is to a
reserved server.

This field is not the same as the private server ID of the server that
initiated the teleport, please see: [DataModel.PrivateServerId](DataModel.md)

See also:

For more information on how to teleport players between servers, see
[Teleporting Between Places](../../../projects/teleport.md).


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Teleport"]

### TeleportAsyncResult.ReservedServerAccessCode

The access code of the reserved server that the players are being
teleported to.


The access code of the reserved server that the players are being
teleported to. This field is populated only if the teleport is to a
reserved server. This allows developers to perform subsequent teleports to
this same reserved server.

For more information on how to teleport players between servers, see
[Teleporting Between Places](../../../projects/teleport.md).


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Teleport"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#teleportasyncresult) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
