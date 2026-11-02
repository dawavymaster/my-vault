---
title: TeleportOptions.ShouldReserveServer — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TeleportOptions/properties/TeleportOptions.ShouldReserveServer
owner: TeleportOptions
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TeleportOptions.yaml
source_sha256: c90542ec624b997314b1cbae6a3a0e77780acbb596028e012b59f0241adc5d79
member_sha256: 46c2ab5d0b021f71cf67a3d405ef0bbaf3e34dee0acee1f95857f69ffaca4154
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportOptions.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TeleportOptions.ShouldReserveServer — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TeleportOptions.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#teleportoptions) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TeleportOptions.ShouldReserveServer: boolean
```

A flag to indicate if a reserved server should be allocated and the
players should then be teleported to this allocation.

This property indicates whether the teleport call should create a new
reserved server. When set to true, a reserved server will be created and
the player(s) will be teleported to the new server.

If set to false, the player(s) will be teleported to the public server
with the specified [TeleportOptions.ServerInstanceId](ServerInstanceId%20-%20property.md) if provided.
When [TeleportOptions.ServerInstanceId](ServerInstanceId%20-%20property.md) is blank or no matching
server is found, a new public server will be created to teleport the
player(s) to.

For more information on how to teleport players between servers, see
[Teleporting Between Places](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/projects/teleport.md).

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Teleport"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportOptions.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TeleportOptions#ShouldReserveServer) · [Exact member record](../../../Records/Members/c1378e8be923ed740acf.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
