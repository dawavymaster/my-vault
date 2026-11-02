---
title: NetworkSettings.RandomizeJoinInstanceOrder — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/NetworkSettings/properties/NetworkSettings.RandomizeJoinInstanceOrder
owner: NetworkSettings
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/NetworkSettings.yaml
source_sha256: 41a5b876eb98a89b43d731cc23215440b0a7669bf5a89fcfde008e14e593291f
member_sha256: 1a093a29d141c28f14a3c7cf0345cb9634182b41fc495cc77d885af4c22aec82
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkSettings.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# NetworkSettings.RandomizeJoinInstanceOrder — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/NetworkSettings.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#networksettings) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated", "NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
NetworkSettings.RandomizeJoinInstanceOrder: boolean
```

Special facility to help catch bugs related to how your experience loads.

Emulates the behavior of a server that has been online a long time by
randomizing the order that instances initially arrive on clients. It is
recommended to keep this setting enabled to help discover potential bugs
while testing in Studio.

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
  "category": "Advanced",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Network"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkSettings.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/NetworkSettings#RandomizeJoinInstanceOrder) · [Exact member record](../../../Records/Members/4e0a79a2f36207fd9565.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
