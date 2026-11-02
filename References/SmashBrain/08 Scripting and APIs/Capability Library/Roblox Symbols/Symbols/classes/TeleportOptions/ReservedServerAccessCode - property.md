---
title: TeleportOptions.ReservedServerAccessCode — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TeleportOptions/properties/TeleportOptions.ReservedServerAccessCode
owner: TeleportOptions
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TeleportOptions.yaml
source_sha256: c90542ec624b997314b1cbae6a3a0e77780acbb596028e012b59f0241adc5d79
member_sha256: 222265bb718233120a44096c1b43f77af78a9c506fa02b996a29fff074467f80
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportOptions.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TeleportOptions.ReservedServerAccessCode — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TeleportOptions.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#teleportoptions) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TeleportOptions.ReservedServerAccessCode: string
```

The reserved server access code that indicates the reserved server that
the teleport should be to.

This property indicates the reserved server access code for the reserved
server that the user(s) should be teleported to.

The access code is obtained either from
[TeleportService:ReserveServerAsync()](../TeleportService/ReserveServerAsync%20-%20method.md) or from
[TeleportAsyncResult.ReservedServerAccessCode](../TeleportAsyncResult/ReservedServerAccessCode%20-%20property.md).

For more information on how to teleport players between servers, see
[Teleporting Between Places](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/projects/teleport.md).

**Type:** `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportOptions.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TeleportOptions#ReservedServerAccessCode) · [Exact member record](../../../Records/Members/fd87043b0ed968e882f0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
