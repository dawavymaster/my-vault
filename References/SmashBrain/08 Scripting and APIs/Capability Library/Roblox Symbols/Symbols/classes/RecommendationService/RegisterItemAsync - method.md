---
title: RecommendationService:RegisterItemAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RecommendationService/methods/RecommendationService:RegisterItemAsync
owner: RecommendationService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RecommendationService.yaml
source_sha256: f6481bd332aba4450fa8796cd4c5363b4433ca2bdd8fc8eae5734a5537cc56a5
member_sha256: c5ec59110586567700685a23f4be78eefc01dc1c1abb003d2f6d119354948920
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RecommendationService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RecommendationService:RegisterItemAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RecommendationService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#recommendationservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
RecommendationService:RegisterItemAsync(player: Player, registerRecommendationItemsRequest: Dictionary) -> Dictionary
```

Registers a new item on the server so it can be included in
recommendations, returning the generated `ItemId` and `ReferenceId`.

This function registers a new item to be included in recommendations. It
requires a `player` object and a `registerRecommendationItemsRequest`
dictionary containing details about the item, such as its content type,
reference ID, and custom tags. It returns a dictionary with the `ItemId`
and the `ReferenceId` of the newly registered item.

When selecting a `ContentType`, choose the type that best represents your
item. Note that different content types are not ranked against each other
directly. Instead, they are mixed into the final recommendation list based
on a configured ratio. For example, a configuration might display one
`Static` item for every ten items. If your experience only features a
single type of content, ensure that all registered items share the same
`ContentType`.

The `ItemId` is a unique ID returned by the `RecommendationService`. All
functions in the `RecommendationService` use the `ItemId` as input and
output.

The `ReferenceId` is a developer-provided identifier for an item. To make
sure that this reference ID is unique, we recommend that you use a UUID.
You can use this reference ID as a key to store rendering-specific
metadata in a data store.

When you register an item, you should only provide information that is
relevant for ranking and recommendations. All other data needed for
rendering should be stored separately in, for example, a data store. This
approach decouples the recommendation logic from the rendering process,
and results in a system that is more modular and easier to maintain.

`Attributes` is a list of content attributes associated with the item.
Each attribute in the list can contain the following fields:

- `AssetId` &mdash; The ID of an asset, such as an image or video.
- `Text` &mdash; A short text string, like a title.
- `Description` &mdash; A longer text description for the attribute.
- `SeekStartTime` / `SeekEndTime` &mdash; The start and end times for
  seeking within video content.
- `TrimStartTime` / `TrimEndTime` &mdash; The start and end times for
  trimming video content.

Common Error Codes:

- **HTTP 403 (Forbidden)** &mdash; This error can occur when you call
  `RegisterItemAsync` from Studio. Even if you run it as a server script
  in Studio, the request is not issued from a Roblox server. To resolve
  this, publish your experience and run it in the Roblox client.
- **HTTP 400 (Bad Request)** &mdash; This error indicates that a parameter
  is malformed. Common causes include a custom tag containing a comma or
  the `Attributes` table exceeding its size limit. If you encounter a 400
  error and have a large `Attributes` table, try reducing its size.
  Remember to only include attributes that are relevant for ranking.

This function can only be called from the **server**.

### Parameters

**player** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The player who created the item.

**registerRecommendationItemsRequest** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A dictionary containing the following fields:

- `ContentType` &mdash; The [RecommendationItemContentType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RecommendationItemContentType.md)
  specifying the type of content. Type is defined in a generic way.
  For example, you can use `Static` for images, `Dynamic` for videos,
  and `Interactive` for 3D models that support interaction.
- `ReferenceId` &mdash; The developer-defined string that uniquely
  identifies the item.
- `Duration` &mdash; The duration of the content in seconds.
- `Attributes` &mdash; The table of attributes for the item, such as
  `AssetId` or `Description`.
- `CustomTags` &mdash; The list of string tags for filtering and
  boosting. Individual custom tags can't contain commas.
- `Visibility` &mdash; The
  [RecommendationItemVisibility](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RecommendationItemVisibility.md)
  enum that controls the item's visibility, such as `Public` or
  `Private`.

### Returns

**Result 1** — `Dictionary`

A table with only two fields: `ItemId` and `ReferenceId`.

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
  "RegisterItemAsync-example"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RecommendationService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RecommendationService#RegisterItemAsync) · [Exact member record](../../../Records/Members/edfa56ec193d5a73b5dc.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
