---
title: MemoryStoreSortedMap:SetAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MemoryStoreSortedMap/methods/MemoryStoreSortedMap:SetAsync
owner: MemoryStoreSortedMap
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MemoryStoreSortedMap.yaml
source_sha256: 8c112b4a32f0f1c7672d28b1bfabf7b71b3ffb083f332e887a6c1bf45df18df6
member_sha256: 70d6541f6c2256de747ccc0322b1c7e00a2e08c1b14577ec189b666987faee4a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreSortedMap.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MemoryStoreSortedMap:SetAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MemoryStoreSortedMap.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#memorystoresortedmap) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MemoryStoreSortedMap:SetAsync(key: string, value: Variant, expiration: int64, sortKey: Variant) -> boolean
```

Sets the value of a key.

Sets the value and sort key of the key overwriting any existing key value
and sort key.

### Parameters

**key** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Key whose value to set.

**value** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Key value to set.

**expiration** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Item expiration, in seconds. The item is automatically removed from
the sorted map once the expiration duration is reached. The maximum
expiration time is 45 days (3,888,000 seconds).

**sortKey** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

**(Optional)** Sort key to set for this key. Accepted types are a
number (integer or decimal) or a string.

### Returns

**Result 1** — `boolean`

`true` if the value of an existing key was overwritten, or `false` if
a new key was added to the sorted map.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreSortedMap.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MemoryStoreSortedMap#SetAsync) · [Exact member record](../../../Records/Members/0ea17b402f2f36a3bbe3.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
