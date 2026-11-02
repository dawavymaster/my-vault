---
title: MemoryStoreSortedMap:GetRangeAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MemoryStoreSortedMap/methods/MemoryStoreSortedMap:GetRangeAsync
owner: MemoryStoreSortedMap
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MemoryStoreSortedMap.yaml
source_sha256: 8c112b4a32f0f1c7672d28b1bfabf7b71b3ffb083f332e887a6c1bf45df18df6
member_sha256: f47b8d89651821e2a81a7c6d7c43eda77ee5c1826ef9815eef89c4bb10a19039
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreSortedMap.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MemoryStoreSortedMap:GetRangeAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MemoryStoreSortedMap.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#memorystoresortedmap) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MemoryStoreSortedMap:GetRangeAsync(direction: SortDirection, count: int, exclusiveLowerBound: Variant, exclusiveUpperBound: Variant) -> Array
```

Retrieves items within a sorted range of keys and sort keys.

Gets items within a sorted range of keys and sort keys.

### Parameters

**direction** — `SortDirection` — [SortDirection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SortDirection.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Sort direction, ascending or descending.

**count** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The number of items to retrieve; the maximum allowed value for this
parameter is 200.

**exclusiveLowerBound** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

**(Optional)** Lower bound, exclusive, for the returned keys. This is
provided as a table where one or both of key and sort key can be
specified: { key: string, sortKey: Variant } .

**exclusiveUpperBound** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

**(Optional)** Upper bound, exclusive, for the returned keys. This is
provided as a table where one or both of key and sort key can be
specified: { key: string, sortKey: Variant } .

### Returns

**Result 1** — `Array`

Item keys, values and sort keys in the requested range.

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
  "retrieving-memorystore-keys"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreSortedMap.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MemoryStoreSortedMap#GetRangeAsync) · [Exact member record](../../../Records/Members/14741c985b63fd405ced.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
