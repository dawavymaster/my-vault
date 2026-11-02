---
title: RecommendationService:RemoveItemAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RecommendationService/methods/RecommendationService:RemoveItemAsync
owner: RecommendationService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RecommendationService.yaml
source_sha256: f6481bd332aba4450fa8796cd4c5363b4433ca2bdd8fc8eae5734a5537cc56a5
member_sha256: 5cd6cb000a9ba2e6a623b6b7f37a2d5b06f500149a5a44e3c10b5d9cba09cd7f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RecommendationService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RecommendationService:RemoveItemAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RecommendationService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#recommendationservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
RecommendationService:RemoveItemAsync(itemId: string) -> ()
```

Removes a registered item from the recommendation system by its `ItemId`.

This function removes an item from the recommendation system. It takes the
`itemId` of the item to be deleted as a parameter.

This function can be called from both the **server** and the **client**,
with the following limitations:

- When called from the server, it can only remove items registered under
  the same `universeId`.
- When called from the client, it can only remove items registered by the
  current `player`.

### Parameters

**itemId** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The itemId to remove.

### Returns

**Result 1** — `()`

No return value.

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
    "Basic"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "RemoveItemAsync-example"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RecommendationService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RecommendationService#RemoveItemAsync) · [Exact member record](../../../Records/Members/f73e1513fa0a81452ff9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
