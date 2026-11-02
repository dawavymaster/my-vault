---
title: RecommendationService:GetRecommendationItemAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RecommendationService/methods/RecommendationService:GetRecommendationItemAsync
owner: RecommendationService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RecommendationService.yaml
source_sha256: f6481bd332aba4450fa8796cd4c5363b4433ca2bdd8fc8eae5734a5537cc56a5
member_sha256: ec1eb1d8f49c775a7dc296d242ba6c73a54d06e90bb272bc2568d949a543816f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RecommendationService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RecommendationService:GetRecommendationItemAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RecommendationService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#recommendationservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
RecommendationService:GetRecommendationItemAsync(itemId: string) -> Dictionary
```

Retrieves a single registered recommendation item by its `ItemId`.

This function returns a single recommendation item by its `ItemId`. This
is useful for getting the details of a specific item without having to
fetch a whole list.

This function can be called only from the **server**.

### Parameters

**itemId** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The ID of the item to retrieve.

### Returns

**Result 1** — `Dictionary`

A dictionary representing the recommendation item with the following
fields:

- `ItemId` &mdash; The unique ID for the item.
- `ReferenceId` &mdash; The developer-provided ID for the item.
- `TracingId` &mdash; An ID for tracking recommendation sessions. This
  will be empty when fetching a single item directly.
- `Creator` &mdash; A table containing the `CreatorId` and
  `CreatorType`.
- `Attributes` &mdash; A list of content attributes associated with
  the item.
- `CustomTags` &mdash; A list of custom string tags.
- `Visibility` &mdash; An enum of type
  [RecommendationItemVisibility](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RecommendationItemVisibility.md).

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
  "GetRecommendationItemAsync-example"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RecommendationService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RecommendationService#GetRecommendationItemAsync) · [Exact member record](../../../Records/Members/edf3ea329425a758e5b6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
