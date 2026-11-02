---
title: DataModel.PrivateServerId — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DataModel/properties/DataModel.PrivateServerId
owner: DataModel
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DataModel.yaml
source_sha256: 6ccd3a610059f42a9384fddbb5fb2daa45fc687c813f83d168b5e0343d5503a5
member_sha256: 985b09563281c032b89b41303b042a1b7746942916803f16daf428bd191b26fe
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataModel.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DataModel.PrivateServerId — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#datamodel) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [ServiceProvider](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ServiceProvider.md).

### Declaration

```text
DataModel.PrivateServerId: string
```

Describes the private server ID of the server, if the server is a private
server or a [reserved server](../TeleportService/ReserveServerAsync%20-%20method.md).

This property describes the private server ID of the server, if the server
is a private server.

If the server is not a private server, then this property will be an empty
string.

#### Private servers

Private servers refer to the following:

- [Private servers](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/monetization/private-servers.md)
  that users can purchase from the games page
- Reserved servers, private servers created by the developer using
  [TeleportService:ReserveServerAsync()](../TeleportService/ReserveServerAsync%20-%20method.md)

#### PrivateServerId vs JobId

The PrivateServerId of a server is different from the
[DataModel.JobId](JobId%20-%20property.md). The [JobId](JobId%20-%20property.md) is the unique
identifier of the current server instance.

Private servers (private or reserved servers) can have multiple server
instances associated with them over time. This is because, although only
one server instance can be running at once for a private server, new
server instances can open and close as players join and leave the game.
For example, no server instance is running when nobody is playing in the
server. The PrivateServerId will be consistent across all of these server
instances, and the [DataModel.JobId](JobId%20-%20property.md) will be unique for each one.

See also:

- [DataModel.PrivateServerOwnerId](PrivateServerOwnerId%20-%20property.md), a property describing the owner
  of a private server
- [TeleportService:ReserveServerAsync()](../TeleportService/ReserveServerAsync%20-%20method.md), a function which creates a
  reserved server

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
  "capabilities": []
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "detecting-private-servers"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataModel.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DataModel#PrivateServerId) · [Exact member record](../../../Records/Members/b98e69c901dfd0737b70.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
