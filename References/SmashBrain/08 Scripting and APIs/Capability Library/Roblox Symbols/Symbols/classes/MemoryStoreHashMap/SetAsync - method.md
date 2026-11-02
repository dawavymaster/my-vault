---
title: MemoryStoreHashMap:SetAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MemoryStoreHashMap/methods/MemoryStoreHashMap:SetAsync
owner: MemoryStoreHashMap
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MemoryStoreHashMap.yaml
source_sha256: 7edecbffc70c862d10bceb123419cd6e708cede80d66102fe412d16404fe3be4
member_sha256: ca727b200e24f954890369d87484135c0af8e35bb01ef40584f9f931bd432bc0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreHashMap.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MemoryStoreHashMap:SetAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MemoryStoreHashMap.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#memorystorehashmap) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MemoryStoreHashMap:SetAsync(key: string, value: Variant, expiration: int64) -> boolean
```

Sets the value of a key in the hash map.

Sets the value of a key in the hash map, overwriting any existing value.

### Parameters

**key** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The key whose value to set.

**value** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The value to set.

**expiration** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Item expiration in seconds, after which the item is automatically
removed from the hash map. The maximum expiration time is 45 days
(3,888,000 seconds).

### Returns

**Result 1** — `boolean`

`true` if the key already had a value that was overwritten, or `false`
if the key was newly created.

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
  "adding-data-hash-map-memory-store"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MemoryStoreHashMap.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MemoryStoreHashMap#SetAsync) · [Exact member record](../../../Records/Members/f5e918926e08a0af220a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
