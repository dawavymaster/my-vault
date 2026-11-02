---
title: MemoryStoreQueue:GetSizeAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MemoryStoreQueue/methods/MemoryStoreQueue:GetSizeAsync
owner: MemoryStoreQueue
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MemoryStoreQueue.yaml
source_sha256: 9eb46e630dcf207595c413ff351792d6e429426a2a49069ea68805de23b0f580
member_sha256: 170a8ca4230947f5e26ff0d80ade28e073463476ec85e4c0101954c7fcf48ecc
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreQueue.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MemoryStoreQueue:GetSizeAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MemoryStoreQueue.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#memorystorequeue) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MemoryStoreQueue:GetSizeAsync(excludeInvisible: boolean = False) -> int
```

Gets the size of the queue.

Returns the number of items currently in the queue. By default the
returned count includes invisible items -- items that have been read with
[MemoryStoreQueue:ReadAsync()](ReadAsync%20-%20method.md) but not yet removed and whose
invisibility timeout has not expired. Set the `excludeInvisible` parameter
to `true` to omit these items from the count; it defaults to `false`. This
method yields until the size is retrieved.

### Parameters

**excludeInvisible** — `boolean`

Default field: `false`.

Determines whether to exclude invisible items from the size count.

### Returns

**Result 1** — `int`

The number of items currently in the queue. Items that have been read
but not yet removed (invisible items) are included in the count unless
`excludeInvisible` is `true`.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreQueue.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MemoryStoreQueue#GetSizeAsync) · [Exact member record](../../../Records/Members/50c9911150921ddbd847.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
