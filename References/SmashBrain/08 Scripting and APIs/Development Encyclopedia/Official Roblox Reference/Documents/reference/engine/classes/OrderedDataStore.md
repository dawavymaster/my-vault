---
title: OrderedDataStore — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/OrderedDataStore.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/OrderedDataStore.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# OrderedDataStore

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/OrderedDataStore.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A GlobalDataStore that also allows for ordered data store entries.


A **OrderedDataStore** is essentially a [GlobalDataStore](GlobalDataStore.md) with the
exception that stored values must be **integers**. It exposes a method
[GetSortedAsync()](OrderedDataStore.md) which allows
inspection of the entries in sorted order using a [DataStorePages](DataStorePages.md)
object.

Ordered data stores do not support versioning and metadata, so
[DataStoreKeyInfo](DataStoreKeyInfo.md) is always `nil` for keys in an
[OrderedDataStore](OrderedDataStore.md). If you need versioning and metadata support, use a
[DataStore](DataStore.md).

Ordered data stores do not support the optional `userIds` parameter for
[SetAsync()](OrderedDataStore.md) or
[IncrementAsync()](OrderedDataStore.md).

See [Data stores](../../../cloud-services/data-stores/index.md) for an
overview on how to use ordered data stores.


**Inherits:** [GlobalDataStore](GlobalDataStore.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

**Code Samples:** ["OrderedDataStore-Basics"]

## Methods

### OrderedDataStore:GetSortedAsync

Returns a [DataStorePages](DataStorePages.md) object.


Returns a [DataStorePages](DataStorePages.md) object. The sort order is determined by
**ascending**, the length of each page by **pageSize**, and
**minValue**/**maxValue** are optional parameters which filter the
results.

See
[Error codes and limits](../../../cloud-services/data-stores/error-codes-and-limits.md)
for request limits and descriptions of the error codes.


**Parameters**

- ascending (`boolean`): A boolean indicating whether the returned data pages are in ascending
order.


- pagesize (`int`): The length of each page. By default is 50. The max allowed value
is 100.


- minValue (`Variant`): Optional parameter. If set, data pages with a value less than
**minValue** will be excluded.


- maxValue (`Variant`): Optional parameter. If set, data pages with a value greater than
**maxValue** will be excluded.


**Returns**

- result (`DataStorePages`): A sorted [DataStorePages](DataStorePages.md) object based on the provided
arguments.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DataStore"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#ordereddatastore) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
