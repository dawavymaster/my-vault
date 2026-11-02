---
title: GlobalDataStore:UpdateAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GlobalDataStore/methods/GlobalDataStore:UpdateAsync
owner: GlobalDataStore
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GlobalDataStore.yaml
source_sha256: 4f28b79752c064460478df8c3a8256b8da22dee605b78e8a0b697f95225cecf7
member_sha256: a2b07ffcd0b1f2c9a53b05e73ed8b58af74a8488469fa598d346802157a66055
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GlobalDataStore.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GlobalDataStore:UpdateAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GlobalDataStore.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#globaldatastore) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GlobalDataStore:UpdateAsync(key: string, transformFunction: Function) -> Tuple
```

Updates a key's value with a new value from the specified callback
function.

This function retrieves the value and metadata of a key from the data
store and updates it with a new value determined by the callback function
specified through the second parameter. If the callback returns `nil`, the
write operation is cancelled and the value remains unchanged.

Values in [GlobalDataStores](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GlobalDataStore.md) are **versioned** as
outlined in
[versioning](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/cloud-services/data-stores/versioning-listing-and-caching.md).
[OrderedDataStores](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/OrderedDataStore.md) do not support versioning, so
calling this method on an ordered data store key will overwrite the
current value and make previous versions inaccessible.

In cases where another game server updated the key in the short timespan
between retrieving the key's current value and setting the key's value,
[GlobalDataStore:UpdateAsync()](UpdateAsync%20-%20method.md) will call the function again,
discarding the result of the previous call. The function will be called as
many times as needed until the data is saved **or** until the callback
function returns `nil`. This can be used to ensure that no data is
overwritten.

Any string being stored in a data store must be valid
[UTF-8](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/utf8.md). In UTF-8, values greater than 127 are used
exclusively for encoding multi-byte codepoints, so a single byte greater
than 127 will not be valid UTF-8 and the
[GlobalDataStore:UpdateAsync()](UpdateAsync%20-%20method.md) attempt will fail.

#### Set vs. Update

[GlobalDataStore:SetAsync()](SetAsync%20-%20method.md) is best for a quick update of a
specific key, and it only counts against the write limit. However, it may
cause data inconsistency if two servers attempt to set the same key at the
same time. [GlobalDataStore:UpdateAsync()](UpdateAsync%20-%20method.md) is safer for handling
multi-server attempts because it reads the current key value (from
whatever server last updated it) before making any changes. However, it's
somewhat slower because it reads before it writes, and it also counts
against both the read and write limit.

#### Callback Function

The callback function accepts two arguments:

- Current value of the key prior to the update.
- [DataStoreKeyInfo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreKeyInfo.md) instance that contains the latest version
  information (this argument can be ignored if metadata is not being
  used).

In turn, the callback function returns up to three values:

- The new value to set for the key.
- An array of [UserIds](../Player/UserId%20-%20property.md) to associate with the key.
  [DataStoreKeyInfo:GetUserIds()](../DataStoreKeyInfo/GetUserIds%20-%20method.md) should be returned unless the
  existing IDs are being changed; otherwise all existing IDs will be
  cleared.
- A Luau table containing metadata to associate with the key.
  [DataStoreKeyInfo:GetMetadata()](../DataStoreKeyInfo/GetMetadata%20-%20method.md) should be returned unless the
  existing metadata is being changed; otherwise all existing metadata will
  be cleared.

If the callback returns `nil` instead, the current server will stop
attempting to update the key.

The callback function cannot yield, so do **not** include calls like
[task.wait()](../../libraries/task/wait%20-%20function.md).

### Parameters

**key** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Key name for which the value should be updated. If
[DataStoreOptions.AllScopes](../DataStoreOptions/AllScopes%20-%20property.md) was set to true when accessing the
data store through [DataStoreService:GetDataStore()](../DataStoreService/GetDataStore%20-%20method.md), this key
name must be prepended with the original scope as in "scope/key".

**transformFunction** — `Function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Transform function that takes the current value and
[DataStoreKeyInfo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreKeyInfo.md) as parameters and returns the new value along
with optional [UserIds](../Player/UserId%20-%20property.md) and metadata.

### Returns

**Result 1** — `Tuple`

The updated value of the entry in the data store with the given key
and a [DataStoreKeyInfo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreKeyInfo.md) instance that includes the version
number, date and time the version was created, and functions to
retrieve [UserIds](../Player/UserId%20-%20property.md) and metadata.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GlobalDataStore.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore#UpdateAsync) · [Exact member record](../../../Records/Members/64b146b1d86e8186c010.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
