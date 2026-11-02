---
title: DataStore:ListKeysAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DataStore/methods/DataStore:ListKeysAsync
owner: DataStore
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DataStore.yaml
source_sha256: 78164e4b9e262e2bd3cf63fca640be7b05b8a5378865d1e33c576aae6197c32b
member_sha256: fe4ff756fe78201653d94d0534215041e6ab2af568df4ec8fe52bf148f818899
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStore.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DataStore:ListKeysAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStore.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#datastore) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [GlobalDataStore](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GlobalDataStore.md).

### Declaration

```text
DataStore:ListKeysAsync(prefix: string, pageSize: int = 0, cursor: string, excludeDeleted: boolean = False) -> DataStoreKeyPages
```

Returns a [DataStoreKeyPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreKeyPages.md) object for enumerating through keys of
a data store.

This function returns a [DataStoreKeyPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreKeyPages.md) object for enumerating
through keys of a data store. It accepts an optional `prefix` parameter to
only locate keys whose names start with the provided prefix.

If [DataStoreOptions.AllScopes](../DataStoreOptions/AllScopes%20-%20property.md) was set to true when accessing the
data store through [DataStoreService:GetDataStore()](../DataStoreService/GetDataStore%20-%20method.md), keys will be
returned with all scopes as prefixes.

### Parameters

**prefix** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

**(Optional)** Prefix to use for locating keys.

**pageSize** — `int`

Default field: `0`.

**(Optional)** Number of items to be returned in each page. If no
value is given, the engine sends a default value of 0 to the data
store web service, which in turn defaults to 50 items per page.

**cursor** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

**(Optional)** Cursor to continue iteration.

**excludeDeleted** — `boolean`

Default field: `false`.

**(Optional)** Exclude deleted keys from being returned.

When enabled ListKeys will check up to 512 keys. If all checked keys
are deleted then it will return an empty list with a cursor to
continue iteration.

### Returns

**Result 1** — `DataStoreKeyPages` — [DataStoreKeyPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreKeyPages.md)

A [DataStoreKeyPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreKeyPages.md) instance that enumerates the keys as
[DataStoreKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreKey.md) instances.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStore.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DataStore#ListKeysAsync) · [Exact member record](../../../Records/Members/53984a580ce0280d1215.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
