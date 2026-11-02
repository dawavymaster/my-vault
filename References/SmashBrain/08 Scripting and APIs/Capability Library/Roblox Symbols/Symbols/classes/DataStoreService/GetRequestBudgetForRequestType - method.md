---
title: DataStoreService:GetRequestBudgetForRequestType — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DataStoreService/methods/DataStoreService:GetRequestBudgetForRequestType
owner: DataStoreService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DataStoreService.yaml
source_sha256: 0768b85f9ed8a2f627eab6a0415207795b47b263784730aefb311f2e312ecadb
member_sha256: bc666a3373947a0b7aabafc99f1debe72cb149e6f0ed109373fc6d1163453784
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DataStoreService:GetRequestBudgetForRequestType — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreService.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#datastoreservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
DataStoreService:GetRequestBudgetForRequestType(requestType: DataStoreRequestType) -> int
```

Returns the number of requests that can be made by the given request type.

This function returns the number of data store requests that the current
place can make based on the given [DataStoreRequestType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DataStoreRequestType.md). Any
requests made that exceed this budget are subject to throttling.
Monitoring and adjusting the frequency of data store requests using this
function is recommended.

### Parameters

**requestType** — `DataStoreRequestType` — [DataStoreRequestType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DataStoreRequestType.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [DataStoreRequestType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DataStoreRequestType.md) to check the budget for.

### Returns

**Result 1** — `int`

The number of data store requests that can currently be made for the
specified request type.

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
  "DataStoreService-GetRequestBudgetForRequestType1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DataStoreService#GetRequestBudgetForRequestType) · [Exact member record](../../../Records/Members/084b7d76376a267aeafe.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
