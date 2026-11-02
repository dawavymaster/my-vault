---
title: DataStoreOptions.AllScopes — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DataStoreOptions/properties/DataStoreOptions.AllScopes
owner: DataStoreOptions
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DataStoreOptions.yaml
source_sha256: 2ea90337172dfdc25f380b09f6c01558724269bb66fe82c4aa1b171315fd28e3
member_sha256: 3b9a588b35d2c38f9581c963b55a287a9e36092ec270e35b9e75b6550ab9327f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreOptions.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DataStoreOptions.AllScopes — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreOptions.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#datastoreoptions) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
DataStoreOptions.AllScopes: boolean
```

Whether the [GlobalDataStore](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GlobalDataStore.md) should work with all scopes.

When set to `true`, the [DataStore](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStore.md) returned by
[DataStoreService:GetDataStore()](../DataStoreService/GetDataStore%20-%20method.md) operates across all scopes instead
of a single scope. The `scope` parameter (second argument) to
`GetDataStore` must be an empty string (`""`) when this property is
enabled; passing a non-empty scope throws an error.

In all-scopes mode, every key is prefixed with its scope and a slash
separator. For example, [DataStore:ListKeysAsync()](../DataStore/ListKeysAsync%20-%20method.md) returns keys
such as `global/player_data_1234` or `houses/house3`. When you create or
access a key, you must include the scope prefix in the format
`scope/keyname`; omitting the slash throws an error.

Default value is `false`.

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
    "DataStore"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreOptions.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DataStoreOptions#AllScopes) · [Exact member record](../../../Records/Members/93becd30b8a50ded7767.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
