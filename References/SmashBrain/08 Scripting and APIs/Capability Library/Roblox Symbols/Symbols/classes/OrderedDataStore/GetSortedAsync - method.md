---
title: OrderedDataStore:GetSortedAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/OrderedDataStore/methods/OrderedDataStore:GetSortedAsync
owner: OrderedDataStore
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/OrderedDataStore.yaml
source_sha256: 18b5dde3777120e63fcdcf307af4f323f8df8e85c9e0ccac05809199835dd96b
member_sha256: b272ea05ab21511a4912f26b851197a50a197bdeda0d88271e92b4cd98d3edfc
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/OrderedDataStore.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# OrderedDataStore:GetSortedAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/OrderedDataStore.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#ordereddatastore) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [GlobalDataStore](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GlobalDataStore.md).

### Declaration

```text
OrderedDataStore:GetSortedAsync(ascending: boolean, pagesize: int, minValue: Variant, maxValue: Variant) -> DataStorePages
```

Returns a [DataStorePages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStorePages.md) object.

Returns a [DataStorePages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStorePages.md) object. The sort order is determined by
**ascending**, the length of each page by **pageSize**, and
**minValue**/**maxValue** are optional parameters which filter the
results.

See
[Error codes and limits](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/cloud-services/data-stores/error-codes-and-limits.md)
for request limits and descriptions of the error codes.

### Parameters

**ascending** — `boolean`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A boolean indicating whether the returned data pages are in ascending
order.

**pagesize** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The length of each page. By default is 50. The max allowed value
is 100.

**minValue** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Optional parameter. If set, data pages with a value less than
**minValue** will be excluded.

**maxValue** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Optional parameter. If set, data pages with a value greater than
**maxValue** will be excluded.

### Returns

**Result 1** — `DataStorePages` — [DataStorePages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStorePages.md)

A sorted [DataStorePages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStorePages.md) object based on the provided
arguments.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/OrderedDataStore.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/OrderedDataStore#GetSortedAsync) · [Exact member record](../../../Records/Members/af492ef9aa2bc5418b53.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
