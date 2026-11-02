---
title: TeleportAsyncResult.PrivateServerId — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TeleportAsyncResult/properties/TeleportAsyncResult.PrivateServerId
owner: TeleportAsyncResult
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TeleportAsyncResult.yaml
source_sha256: d8d2436a33126f1670b165c1587c7944e1aef0764e0e649db62afd3929ce9f80
member_sha256: 5ecf42776253e569d776949b0dad61c4a2ee75dfc398fd01c9e798d91f875dec
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportAsyncResult.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TeleportAsyncResult.PrivateServerId — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TeleportAsyncResult.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#teleportasyncresult) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TeleportAsyncResult.PrivateServerId: string
```

The private server ID of the reserved server that the players are being
teleported to.

The private server ID of the reserved server that the players are being
teleported to. This field is populated only if the teleport is to a
reserved server.

This field is not the same as the private server ID of the server that
initiated the teleport, please see: [DataModel.PrivateServerId](../DataModel/PrivateServerId%20-%20property.md)

See also:

For more information on how to teleport players between servers, see
[Teleporting Between Places](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/projects/teleport.md).

**Type:** `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": true
  },
  "capabilities": [
    "Teleport"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportAsyncResult.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TeleportAsyncResult#PrivateServerId) · [Exact member record](../../../Records/Members/22f760e36b3034ab2930.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
