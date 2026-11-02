---
title: MemoryStoreQueue:AddAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MemoryStoreQueue/methods/MemoryStoreQueue:AddAsync
owner: MemoryStoreQueue
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MemoryStoreQueue.yaml
source_sha256: 9eb46e630dcf207595c413ff351792d6e429426a2a49069ea68805de23b0f580
member_sha256: f4344279dfddae30beae8011d233934fba686126efaff412dde36559d30d9b63
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreQueue.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MemoryStoreQueue:AddAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MemoryStoreQueue.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#memorystorequeue) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MemoryStoreQueue:AddAsync(value: Variant, expiration: int64, priority: double = 0) -> ()
```

Adds an item to the queue.

Adds an item to the queue with the given priority and expiration. Items
with a higher `priority` are retrieved from the queue before items with a
lower priority, and items with the same priority are retrieved in the
order they were added; `priority` defaults to 0. The `expiration` value,
in seconds, sets how long the item remains in the queue before it is
automatically removed. This method yields until the item has been added.

### Parameters

**value** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The value of the item to add to the queue.

**expiration** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Item expiration time, in seconds, after which the item will be
automatically removed from the queue.

**priority** — `double`

Default field: `0`.

Item priority. Items with higher priority are retrieved from the queue
before items with lower priority.

### Returns

**Result 1** — `()`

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreQueue.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MemoryStoreQueue#AddAsync) · [Exact member record](../../../Records/Members/c94167340e54f9a4a597.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
