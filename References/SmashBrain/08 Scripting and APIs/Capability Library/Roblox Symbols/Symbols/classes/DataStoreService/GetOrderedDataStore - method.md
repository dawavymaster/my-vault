---
title: DataStoreService:GetOrderedDataStore — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DataStoreService/methods/DataStoreService:GetOrderedDataStore
owner: DataStoreService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DataStoreService.yaml
source_sha256: 0768b85f9ed8a2f627eab6a0415207795b47b263784730aefb311f2e312ecadb
member_sha256: 76ff3878972c038a42e80d4f3e69527933a3aa420da0c9a2a10547ddc1881c0c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DataStoreService:GetOrderedDataStore — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreService.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#datastoreservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
DataStoreService:GetOrderedDataStore(name: string, scope: string = global) -> OrderedDataStore
```

Get an [OrderedDataStore](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/OrderedDataStore.md) given a name and optional scope.

This method returns an [OrderedDataStore](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/OrderedDataStore.md), similar to the way
[GetDataStore()](GetDataStore%20-%20method.md) does with
[GlobalDataStores](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GlobalDataStore.md). Subsequent calls to this method
with the same name/scope will return the same object.

### Parameters

**name** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Name of the ordered data store.

**scope** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `"global"`.

**(Optional)** A string specifying the scope. Default is "global".

### Returns

**Result 1** — `OrderedDataStore` — [OrderedDataStore](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/OrderedDataStore.md)

An [OrderedDataStore](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/OrderedDataStore.md) instance with the provided name and scope.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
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
  "OrderedDataStore-Basics"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DataStoreService#GetOrderedDataStore) · [Exact member record](../../../Records/Members/c42a8c887fa0e9aac4cf.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
