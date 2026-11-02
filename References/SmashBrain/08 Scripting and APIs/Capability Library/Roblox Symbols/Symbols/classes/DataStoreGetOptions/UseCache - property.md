---
title: DataStoreGetOptions.UseCache — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DataStoreGetOptions/properties/DataStoreGetOptions.UseCache
owner: DataStoreGetOptions
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DataStoreGetOptions.yaml
source_sha256: 99a0d117c4c0a6425fe32cb5324d9700c2cd901cc78d840bebe339563720bf26
member_sha256: 0ed5d006ca0afe8437915fa430d4a30732f7cb5f1ef587134cdd8a125950fa37
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreGetOptions.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DataStoreGetOptions.UseCache — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreGetOptions.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#datastoregetoptions) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
DataStoreGetOptions.UseCache: boolean
```

Specifies whether [GlobalDataStore:GetAsync()](../GlobalDataStore/GetAsync%20-%20method.md) can return a locally
cached value.

This property controls whether [GlobalDataStore:GetAsync()](../GlobalDataStore/GetAsync%20-%20method.md) may
return a locally cached value instead of fetching from the data store
backend. It defaults to `true`.

When `true`, if a cached value for the key exists and has not expired,
[GlobalDataStore:GetAsync()](../GlobalDataStore/GetAsync%20-%20method.md) returns that cached value immediately
without a backend request. When `false`, the cache is bypassed and the
call always retrieves the latest value from the data store backend.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreGetOptions.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DataStoreGetOptions#UseCache) · [Exact member record](../../../Records/Members/32fa9e8d9494f7571a68.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
