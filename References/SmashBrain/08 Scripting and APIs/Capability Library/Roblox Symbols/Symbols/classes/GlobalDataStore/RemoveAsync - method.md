---
title: GlobalDataStore:RemoveAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GlobalDataStore/methods/GlobalDataStore:RemoveAsync
owner: GlobalDataStore
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GlobalDataStore.yaml
source_sha256: 4f28b79752c064460478df8c3a8256b8da22dee605b78e8a0b697f95225cecf7
member_sha256: 785b10485165a19a678733ac716ae40e04e6caf39e1963adc884ce6164cd89ff
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GlobalDataStore.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GlobalDataStore:RemoveAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GlobalDataStore.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#globaldatastore) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GlobalDataStore:RemoveAsync(key: string) -> Tuple
```

Removes the specified key while also retaining an accessible version.

This function marks the specified key as deleted by creating a new
"tombstone" version of the key. Prior to this, it returns the latest
version prior to the remove call.

After a key is removed via this function,
[GlobalDataStore:GetAsync()](GetAsync%20-%20method.md) calls for the key will return `nil`.
Older versions of the key remain accessible through
[DataStore:ListVersionsAsync()](../DataStore/ListVersionsAsync%20-%20method.md) and
[DataStore:GetVersionAsync()](../DataStore/GetVersionAsync%20-%20method.md), assuming they have not expired.

[OrderedDataStore](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/OrderedDataStore.md) does not support versioning, so calling
[RemoveAsync()](RemoveAsync%20-%20method.md) on an
[OrderedDataStore](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/OrderedDataStore.md) key will permanently delete it.

Removed objects will be deleted permanently after 30 days.

If the previous values were already deleted via
[GlobalDataStore:RemoveAsync()](RemoveAsync%20-%20method.md) or
[DataStore:RemoveVersionAsync()](../DataStore/RemoveVersionAsync%20-%20method.md), the function will return `nil`,
`nil` for value and [DataStoreKeyInfo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreKeyInfo.md) respectively.

### Parameters

**key** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Key name to be removed. If [DataStoreOptions.AllScopes](../DataStoreOptions/AllScopes%20-%20property.md) was set
to true when accessing the data store through
[DataStoreService:GetDataStore()](../DataStoreService/GetDataStore%20-%20method.md), this key name must be
prepended with the original scope as in "scope/key".

### Returns

**Result 1** — `Tuple`

The value of the data store prior to deletion and a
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GlobalDataStore.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore#RemoveAsync) · [Exact member record](../../../Records/Members/552dfbcf6e86082d25f6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
