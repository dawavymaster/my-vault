---
title: RecommendationService:GenerateItemListAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RecommendationService/methods/RecommendationService:GenerateItemListAsync
owner: RecommendationService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RecommendationService.yaml
source_sha256: f6481bd332aba4450fa8796cd4c5363b4433ca2bdd8fc8eae5734a5537cc56a5
member_sha256: 3dd379da1a0538b19480852620ff3c70e1322967b54f3af56b614ac001194a29
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RecommendationService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RecommendationService:GenerateItemListAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RecommendationService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#recommendationservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
RecommendationService:GenerateItemListAsync(generateRecommendationItemListRequest: Dictionary) -> RecommendationPages
```

Returns a paginated list of personalized recommendation items for the
specified request configuration.

This function returns a paginated list of recommended items based on a
given request. The request can specify criteria such as configuration
name, location, and page size to tailor the recommendations. It returns a
[RecommendationPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RecommendationPages.md) object that can be used to iterate through the
list of items.

The `ConfigName` parameter determines how the recommendation engine ranks
and returns items. For example, you can have configurations that optimize
for views, likes, or purchases. For the ranking to be effective, you must
ensure that you are logging the corresponding user interactions using
[LogImpressionEvent](LogImpressionEvent%20-%20method.md) and
[LogActionEvent](LogActionEvent%20-%20method.md).

Supported `ConfigName` are:

- `MaximizeTimespent`: Optimizes recommendations to prioritize content
  that engages users for longer periods.
- `MaximizeReactions`: Optimizes recommendations to highlight content that
  generates the most user reactions, such as likes and favorites.
- `MaximizePlays`: Optimizes recommendations to prioritize content that
  generates the most `Play` actions. To use this configuration
  effectively, you must log both impressions and `Play` actions. It's
  recommended to filter for "quality" plays (for example play duration
  greater than 60 seconds) before logging to reduce noise and improve the
  system's learning accuracy.
- `MaximizeEngagement`: Optimizes recommendations through a balanced
  approach that considers multiple engagement signals, including quality
  views and reactions. This config is designed to highlight content that
  performs well across different engagement areas.
- `PlayerSpecific`: Returns public items created by the player specified
  in the request and sorted by the most recent creation time. To use this
  config, you must pass the `UserId` in the `CustomContexts`.
- `RecentlyAdded`: Returns items sorted by how recent they are, and
  displays the most recently added public content first.
- `MaximizeJoins`: Optimizes recommendations to prioritize game joins.
  This configuration is exclusive to Roblox Moments and focuses on
  maximizing interactions leading to a teleport. In contrast,
  `MaximizePlays` is purely optimizing `Play` actions.
- `PlayerOwnedItems`: Displays the user's own creations sorted by creation
  time. This config requires user authentication because it displays
  private items. This config is only available on the **client**.

This function can be called from both the **server** and the **client**.
When called from the server, you must pass the `UserId` in the
`CustomContexts`.

### Parameters

**generateRecommendationItemListRequest** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A dictionary containing the following fields:

- `ConfigName` &mdash; A unique ID for the specific configuration.
  This determines how the candidates are ranked.
- `LocationId` &mdash; A developer-defined string that specifies the
  location where the recommendation is used, such as `"For_you"` or
  `"Lobby"`. This parameter will not affect the items returned, and it
  can help you track the performance of multiple recommendation
  features within your experience. Recommendation metrics for each
  individual location will be displayed in the Creator Hub.
  `LocationId` **must** be a string and cannot be `"Other"` or
  `"other"` as these values are reserved by the Creator Hub.
- `PageSize` &mdash; The number of items returned for each page.
- `BoostCustomTags` &mdash; A list of string tags. Any item with this
  tag will be boosted in ranking. Supports boosting one tag.
- `CustomContexts` &mdash; A table of key-value pairs used to pass in
  additional context data for ranking. For example, `UserId` for a
  Server script.

### Returns

**Result 1** — `RecommendationPages` — [RecommendationPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RecommendationPages.md)

A `RecommendationPages` object containing the paginated list of
recommended items for the given request configuration.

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
  "GenerateItemListAsync-example"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RecommendationService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RecommendationService#GenerateItemListAsync) · [Exact member record](../../../Records/Members/50e8ac8761b150606683.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
