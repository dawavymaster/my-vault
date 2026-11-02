---
title: MemoryStoreQueue:ReadAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MemoryStoreQueue/methods/MemoryStoreQueue:ReadAsync
owner: MemoryStoreQueue
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MemoryStoreQueue.yaml
source_sha256: 9eb46e630dcf207595c413ff351792d6e429426a2a49069ea68805de23b0f580
member_sha256: ddac19275241d36783539f15e03e087ab93095cd80cac449f9cbb19b7bcba0f2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreQueue.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MemoryStoreQueue:ReadAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MemoryStoreQueue.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#memorystorequeue) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MemoryStoreQueue:ReadAsync(count: int, allOrNothing: boolean = False, waitTimeout: double = -1) -> Tuple
```

Reads one or more items from the queue.

Reads one or more items from the queue as a single atomic operation.

This method does not automatically delete the returned items from the
queue but makes them invisible to other ReadAsync calls for the period of
the invisibility timeout. The items must be explicitly removed from the
queue with [MemoryStoreQueue:RemoveAsync()](RemoveAsync%20-%20method.md) before the invisibility
timeout expires. The invisibility timeout defaults to 30 seconds unless a
different value was provided in [MemoryStoreService:GetQueue()](../MemoryStoreService/GetQueue%20-%20method.md).

### Parameters

**count** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Number of items to read. The maximum allowed value of this parameter
is 100.

**allOrNothing** — `boolean`

Default field: `false`.

Controls the behavior of the method in the case the queue has fewer
than `count` items: if set to false the method returns all available
items; if set to true, it returns no items. The default value is
false.

**waitTimeout** — `double`

Default field: `-1`.

The duration, in seconds, for which the method will wait if the
required number of items is not immediately available in the queue.
Reads are attempted every two seconds during this period. This
parameter can be set to zero to indicate no wait. If this parameter is
not provided or set to -1, the method will wait indefinitely.

### Returns

**Result 1** — `Tuple`

A tuple of two elements. The first element is an array of item values
read from the queue. The second element is a string identifier that
should be passed to [MemoryStoreQueue:RemoveAsync()](RemoveAsync%20-%20method.md) to
permanently remove these items from the queue.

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
  "using-a-memorystorequeue"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreQueue.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MemoryStoreQueue#ReadAsync) · [Exact member record](../../../Records/Members/7a52eb0e9d9ffcc3cfc8.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
