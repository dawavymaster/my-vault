---
title: DataStoreRequestType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/DataStoreRequestType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DataStoreRequestType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DataStoreRequestType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DataStoreRequestType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates the type of data store request being made.


Categorizes data store operations for use with
[DataStoreService:GetRequestBudgetForRequestType()](../classes/DataStoreService.md), which returns the
remaining per-server request budget for a given category.

The enum contains two sets of values. The **legacy** values (`GetAsync`,
`SetIncrementAsync`, `UpdateAsync`, `GetSortedAsync`,
`SetIncrementSortedAsync`, `OnUpdate`, `ListAsync`, `GetVersionAsync`, and
`RemoveVersionAsync`) should not be used. The **modern** values
(`StandardRead`, `StandardWrite`, `StandardList`, `StandardRemove`,
`OrderedRead`, `OrderedWrite`, `OrderedList`, and `OrderedRemove`) correspond
to the newer [DataStore](../classes/DataStore.md) and [OrderedDataStore](../classes/OrderedDataStore.md) API families that
use universe-level and per-server limits.


## Items

### GetAsync

Refers to [GetAsync()](../classes/GlobalDataStore.md) and the read of
[UpdateAsync()](../classes/GlobalDataStore.md).


**Value:** 0

### SetIncrementAsync

Refers to [SetAsync()](../classes/DataStore.md),
[IncrementAsync()](../classes/DataStore.md),
[RemoveAsync()](../classes/DataStore.md), and the write of
[UpdateAsync()](../classes/DataStore.md) when it returns a non-`nil`
value.


**Value:** 1

### UpdateAsync

Refers to [UpdateAsync()](../classes/GlobalDataStore.md).


**Value:** 2

### GetSortedAsync

Refers to [GetSortedAsync()](../classes/OrderedDataStore.md).


**Value:** 3

### SetIncrementSortedAsync

Refers to [SetAsync()](../classes/OrderedDataStore.md)
[IncrementAsync()](../classes/OrderedDataStore.md),
[RemoveAsync()](../classes/OrderedDataStore.md), and the write of
[UpdateAsync()](../classes/OrderedDataStore.md) while using an
[OrderedDataStore](../classes/OrderedDataStore.md).


**Value:** 4

### OnUpdate

Refers to [OnUpdate()](../classes/GlobalDataStore.md).


**Value:** 5

### ListAsync

Refers to [ListKeysAsync()](../classes/DataStore.md) and
[ListVersionsAsync()](../classes/DataStore.md).


**Value:** 6

### GetVersionAsync

Refers to [GetVersionAsync()](../classes/DataStore.md).


**Value:** 7

### RemoveVersionAsync

Refers to [RemoveVersionAsync()](../classes/DataStore.md).


**Value:** 8

### StandardRead

Refers to [GetAsync()](../classes/DataStore.md),
[GetVersionAsync()](../classes/DataStore.md),
[GetVersionAtTimeAsync()](../classes/DataStore.md), and the
read of [UpdateAsync()](../classes/DataStore.md) for
[DataStore](../classes/DataStore.md).


**Value:** 9

### StandardWrite

Refers to [SetAsync()](../classes/DataStore.md),
[IncrementAsync()](../classes/DataStore.md), and the write of
[UpdateAsync()](../classes/DataStore.md) for
[DataStore](../classes/DataStore.md).


**Value:** 10

### StandardList

Refers to
[ListDataStoresAsync()](../classes/DataStoreService.md), and
[ListKeysAsync()](../classes/DataStore.md) and
[ListVersionsAsync()](../classes/DataStore.md) for
[DataStore](../classes/DataStore.md).


**Value:** 11

### StandardRemove

Refers to [RemoveAsync()](../classes/DataStore.md) for
[DataStore](../classes/DataStore.md).


**Value:** 12

### OrderedRead

Refers to [GetAsync()](../classes/OrderedDataStore.md) and the read of
[UpdateAsync()](../classes/OrderedDataStore.md) for
[OrderedDataStore](../classes/OrderedDataStore.md).


**Value:** 13

### OrderedWrite

Refers to [SetAsync()](../classes/OrderedDataStore.md),
[IncrementAsync()](../classes/OrderedDataStore.md), and the write
of [UpdateAsync()](../classes/OrderedDataStore.md) for
[OrderedDataStore](../classes/OrderedDataStore.md).


**Value:** 14

### OrderedList

Refers to [GetSortedAsync()](../classes/OrderedDataStore.md) for
[OrderedDataStore](../classes/OrderedDataStore.md).
GetRequestBudgetForRequestType()`with this enum will return`0`.


**Value:** 15

### OrderedRemove

Refers to [RemoveAsync()](../classes/OrderedDataStore.md) for
[OrderedDataStore](../classes/OrderedDataStore.md).


**Value:** 16

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
