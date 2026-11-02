---
title: DataStore:ListVersionsAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DataStore/methods/DataStore:ListVersionsAsync
owner: DataStore
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DataStore.yaml
source_sha256: 78164e4b9e262e2bd3cf63fca640be7b05b8a5378865d1e33c576aae6197c32b
member_sha256: 6a059e7c8a040b8f502d33e9e849a1b8574e70b0ebfa46787786a5391d994e1e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStore.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DataStore:ListVersionsAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStore.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#datastore) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [GlobalDataStore](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GlobalDataStore.md).

### Declaration

```text
DataStore:ListVersionsAsync(key: string, sortDirection: SortDirection = Ascending, minDate: int64 = 0, maxDate: int64 = 0, pageSize: int = 0) -> DataStoreVersionPages
```

Enumerates all versions of a key.

This function enumerates versions of the specified key in either ascending
or descending order specified by a [SortDirection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SortDirection.md) parameter. It can
optionally filter the returned versions by minimum and maximum timestamp.

### Parameters

**key** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Key name for the versions to list. If
[DataStoreOptions.AllScopes](../DataStoreOptions/AllScopes%20-%20property.md) was set to true when accessing the
data store through [DataStoreService:GetDataStore()](../DataStoreService/GetDataStore%20-%20method.md), this key
name must be prepended with the original scope as in "scope/key".

**sortDirection** — `SortDirection` — [SortDirection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SortDirection.md)

Default field: `"Ascending"`.

**(Optional)** Enum specifying ascending or descending sort order.

**minDate** — `int64`

Default field: `0`.

**(Optional)** Unix timestamp in milliseconds after which the versions
should be listed.

**maxDate** — `int64`

Default field: `0`.

**(Optional)** Unix timestamp in milliseconds up to which the versions
should be listed.

**pageSize** — `int`

Default field: `0`.

**(Optional)** Number of items to be returned in each page. If no
value is given, the engine sends a default value of 0 to the data
store web service, which in turn defaults to 1024 items per page.

### Returns

**Result 1** — `DataStoreVersionPages` — [DataStoreVersionPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreVersionPages.md)

A [DataStoreVersionPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreVersionPages.md) instance that enumerates all the
versions of the key as [DataStoreObjectVersionInfo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreObjectVersionInfo.md) instances.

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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "retrieving-datastore-versions-with-a-date-filter"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStore.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DataStore#ListVersionsAsync) · [Exact member record](../../../Records/Members/85e5c1ce0287575c0cb2.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
