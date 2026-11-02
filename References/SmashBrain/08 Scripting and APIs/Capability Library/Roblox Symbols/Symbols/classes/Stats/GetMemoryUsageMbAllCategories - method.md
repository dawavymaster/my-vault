---
title: Stats:GetMemoryUsageMbAllCategories — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Stats/methods/Stats:GetMemoryUsageMbAllCategories
owner: Stats
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Stats.yaml
source_sha256: 8a22b1eec1f9859a7ed1bca1216c63ba001e2bdf2d7f01c64c71a4f77176a156
member_sha256: 0fd8cf13cdca25213609822078c31beeb46260bea29f4e5f396d397e296b0d53
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Stats.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Stats:GetMemoryUsageMbAllCategories — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Stats.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#stats) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Stats:GetMemoryUsageMbAllCategories() -> Array
```

Returns the number of megabytes that are being consumed by all available
categories, or an empty array if
[MemoryTrackingEnabled](MemoryTrackingEnabled%20-%20property.md) is `false`.

Returns the number of megabytes that are being consumed by all available
categories. If [MemoryTrackingEnabled](MemoryTrackingEnabled%20-%20property.md)
is `false`, calling `GetMemoryUsageMbAllCategories()` will return an empty
array and emit a warning to the console.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Array`

An array of numbers in which each entry is the memory, in megabytes,
consumed by one memory category, ordered to match the categories
returned by [Stats:GetMemoryCategoryNames()](GetMemoryCategoryNames%20-%20method.md). Returns an empty
array if [MemoryTrackingEnabled](MemoryTrackingEnabled%20-%20property.md) is
`false`.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "InternalTest"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Stats.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Stats#GetMemoryUsageMbAllCategories) · [Exact member record](../../../Records/Members/bbd2cd22295e49bfcb1d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
