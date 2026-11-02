---
title: GlobalDataStore:SetAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GlobalDataStore/methods/GlobalDataStore:SetAsync
owner: GlobalDataStore
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GlobalDataStore.yaml
source_sha256: 4f28b79752c064460478df8c3a8256b8da22dee605b78e8a0b697f95225cecf7
member_sha256: e05b45b9ad7b90eabdb128bc153d17cb24b6a7f4c0b8a7c1e1bd85e89ba2b7ed
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GlobalDataStore.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GlobalDataStore:SetAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GlobalDataStore.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#globaldatastore) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GlobalDataStore:SetAsync(key: string, value: Variant, userIds: Array = {}, options: DataStoreSetOptions = nil) -> Variant
```

Sets the value of the data store for the given key.

This function sets the latest value, [UserIds](../Player/UserId%20-%20property.md), and
metadata for the given key.

Values in [GlobalDataStores](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GlobalDataStore.md) are **versioned** as
outlined in
[versioning](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/cloud-services/data-stores/versioning-listing-and-caching.md).
[OrderedDataStores](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/OrderedDataStore.md) do not support versioning, so
calling this method on an ordered data store key will overwrite the
current value and make previous versions inaccessible.

Metadata definitions must always be updated with a value, even if there
are no changes to the current value; otherwise the current value will be
lost.

Any string being stored in a data store must be valid
[UTF-8](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/utf8.md). In UTF-8, values greater than 127 are used
exclusively for encoding multi-byte codepoints, so a single byte greater
than 127 will not be valid UTF-8 and the
[GlobalDataStore:SetAsync()](SetAsync%20-%20method.md) attempt will fail.

#### Set vs. Update

[GlobalDataStore:SetAsync()](SetAsync%20-%20method.md) is best for a quick update of a
specific key, and it only counts against the write limit. However, it may
cause data inconsistency if two servers attempt to set the same key at the
same time. [GlobalDataStore:UpdateAsync()](UpdateAsync%20-%20method.md) is safer for handling
multi-server attempts because it reads the current key value (from
whatever server last updated it) before making any changes. However, it's
somewhat slower because it reads before it writes, and it also counts
against both the read and write limit.

### Parameters

**key** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Key name for which the value should be set. If
[DataStoreOptions.AllScopes](../DataStoreOptions/AllScopes%20-%20property.md) was set to true when accessing the
data store through [DataStoreService:GetDataStore()](../DataStoreService/GetDataStore%20-%20method.md), this key
name must be prepended with the original scope as in "scope/key".

**value** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The value that the data store key will be set to.

**userIds** — `Array`

Default field: `"{}"`.

Table of [UserIds](../Player/UserId%20-%20property.md), highly recommended to assist
with GDPR tracking/removal.

**options** — `DataStoreSetOptions` — [DataStoreSetOptions](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreSetOptions.md)

Default field: `"nil"`.

**(Optional)** [DataStoreSetOptions](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreSetOptions.md) instance that allows for
metadata specification on the key.

### Returns

**Result 1** — `Variant`

The version identifier of the newly created version. It can be used to
retrieve key info using
[GetVersionAsync()](../DataStore/GetVersionAsync%20-%20method.md) or to remove it
using [RemoveVersionAsync()](../DataStore/RemoveVersionAsync%20-%20method.md).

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GlobalDataStore.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore#SetAsync) · [Exact member record](../../../Records/Members/7f57a1c5e6abf276ad04.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
