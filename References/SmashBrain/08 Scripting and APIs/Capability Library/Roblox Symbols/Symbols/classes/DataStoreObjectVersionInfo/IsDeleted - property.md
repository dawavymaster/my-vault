---
title: DataStoreObjectVersionInfo.IsDeleted — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DataStoreObjectVersionInfo/properties/DataStoreObjectVersionInfo.IsDeleted
owner: DataStoreObjectVersionInfo
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DataStoreObjectVersionInfo.yaml
source_sha256: acc45e434d1a76eb0073176691895c52622ed23e335f1b82da0d4d32936fe7e8
member_sha256: 12a1ecef3b7e7ac1cb92ae55b38716fea7c5168da07dace1c567720a43e08666
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreObjectVersionInfo.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DataStoreObjectVersionInfo.IsDeleted — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreObjectVersionInfo.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#datastoreobjectversioninfo) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
DataStoreObjectVersionInfo.IsDeleted: boolean
```

Whether the version has been marked as deleted.

This property describes whether the version has been marked as deleted.
Deleted versions will be permanently deleted after 30 days.

**Type:** `boolean`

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
    "DataStore"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreObjectVersionInfo.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DataStoreObjectVersionInfo#IsDeleted) · [Exact member record](../../../Records/Members/21316ebfeb0152bb3bdb.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
