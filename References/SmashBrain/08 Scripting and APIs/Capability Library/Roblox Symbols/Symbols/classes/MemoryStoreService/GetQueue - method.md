---
title: MemoryStoreService:GetQueue — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MemoryStoreService/methods/MemoryStoreService:GetQueue
owner: MemoryStoreService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MemoryStoreService.yaml
source_sha256: d3ace358fb6db77970a714df9a4569ef9ee02ca90b9fd529dc465efcbb5ecc28
member_sha256: e44ee8eaf781e857c5b69fa93a9bafef6bb56c77f9002b9d9de56bc97f29422b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MemoryStoreService:GetQueue — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MemoryStoreService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#memorystoreservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MemoryStoreService:GetQueue(name: string, invisibilityTimeout: int = 30) -> MemoryStoreQueue
```

Returns a [MemoryStoreQueue](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MemoryStoreQueue.md) instance for the provided name.

Returns a [MemoryStoreQueue](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MemoryStoreQueue.md) instance for the provided name. The
name is global within the game, thus any place that uses the same name
accesses the same queue.

### Parameters

**name** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Name of the queue.

**invisibilityTimeout** — `int`

Default field: `30`.

**(Optional)** Invisibility timeout, in seconds, for read operations
through this queue instance. If not provided, defaults to 30 seconds.

### Returns

**Result 1** — `MemoryStoreQueue` — [MemoryStoreQueue](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MemoryStoreQueue.md)

A [MemoryStoreQueue](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MemoryStoreQueue.md) instance for the provided name.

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

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MemoryStoreService#GetQueue) · [Exact member record](../../../Records/Members/7a55a33f81f253f9141f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
