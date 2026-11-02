---
title: GlobalDataStore:IncrementAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GlobalDataStore/methods/GlobalDataStore:IncrementAsync
owner: GlobalDataStore
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GlobalDataStore.yaml
source_sha256: 4f28b79752c064460478df8c3a8256b8da22dee605b78e8a0b697f95225cecf7
member_sha256: 2f8d6e5619ef00c926e15453b96174d970164f5265c02dfa610e35c824bbaa54
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GlobalDataStore.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GlobalDataStore:IncrementAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GlobalDataStore.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#globaldatastore) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GlobalDataStore:IncrementAsync(key: string, delta: int = 1, userIds: Array = {}, options: DataStoreIncrementOptions = nil) -> Variant
```

Increments the value of a key by the provided amount (both must be
integers).

This function increments the value of a key by the provided amount (both
must be integers).

Values in [GlobalDataStores](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GlobalDataStore.md) are **versioned** as
outlined in
[versioning](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/cloud-services/data-stores/versioning-listing-and-caching.md).
[OrderedDataStores](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/OrderedDataStore.md) do not support versioning, so
calling this method on an ordered data store key will overwrite the
current value with the incremented value and make previous versions
inaccessible.

### Parameters

**key** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Key name for which the value should be updated. If
[DataStoreOptions.AllScopes](../DataStoreOptions/AllScopes%20-%20property.md) was set to true when accessing the
data store through [DataStoreService:GetDataStore()](../DataStoreService/GetDataStore%20-%20method.md), this key
name must be prepended with the original scope as in "scope/key".

**delta** — `int`

Default field: `1`.

Amount to increment the current value by.

**userIds** — `Array`

Default field: `"{}"`.

**(Optional)** A table of [UserIds](../Player/UserId%20-%20property.md) to associate
with the key.

**options** — `DataStoreIncrementOptions` — [DataStoreIncrementOptions](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreIncrementOptions.md)

Default field: `"nil"`.

**(Optional)** [DataStoreIncrementOptions](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreIncrementOptions.md) instance that
combines multiple additional parameters as custom metadata and allows
for future extensibility.

### Returns

**Result 1** — `Variant`

The updated value of the entry in the data store with the given key.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GlobalDataStore.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore#IncrementAsync) · [Exact member record](../../../Records/Members/36bd278b2eaeb6c9b662.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
