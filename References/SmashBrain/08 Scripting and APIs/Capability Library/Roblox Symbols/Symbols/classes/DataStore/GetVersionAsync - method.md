---
title: DataStore:GetVersionAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DataStore/methods/DataStore:GetVersionAsync
owner: DataStore
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DataStore.yaml
source_sha256: 78164e4b9e262e2bd3cf63fca640be7b05b8a5378865d1e33c576aae6197c32b
member_sha256: 1046819913f3dba3c195606590d974cc32200237e99596628da2756cd99741d0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStore.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DataStore:GetVersionAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStore.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#datastore) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [GlobalDataStore](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GlobalDataStore.md).

### Declaration

```text
DataStore:GetVersionAsync(key: string, version: string) -> Tuple
```

Retrieves the specified key version.

This function retrieves the specified key version as well as a
[DataStoreKeyInfo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreKeyInfo.md) instance. A version identifier can be found
through [DataStore:ListVersionsAsync()](ListVersionsAsync%20-%20method.md) or alternatively be the
identifier returned by [GlobalDataStore:SetAsync()](../GlobalDataStore/SetAsync%20-%20method.md).

### Parameters

**key** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Key name for which the version info is requested. If
[DataStoreOptions.AllScopes](../DataStoreOptions/AllScopes%20-%20property.md) was set to true when accessing the
data store through [DataStoreService:GetDataStore()](../DataStoreService/GetDataStore%20-%20method.md), this key
name must be prepended with the original scope as in "scope/key".

**version** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Version number of the key for which the version info is requested.

### Returns

**Result 1** — `Tuple`

The value of the key at the specified version and a
[DataStoreKeyInfo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreKeyInfo.md) instance that includes the version number,
date and time the version was created, and functions to retrieve
[UserIds](../Player/UserId%20-%20property.md) and metadata.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "DataStore"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStore.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DataStore#GetVersionAsync) · [Exact member record](../../../Records/Members/62a30f5207d57e1f76c2.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
