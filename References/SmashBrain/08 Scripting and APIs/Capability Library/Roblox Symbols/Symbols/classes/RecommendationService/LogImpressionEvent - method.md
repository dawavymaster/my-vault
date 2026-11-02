---
title: RecommendationService:LogImpressionEvent — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RecommendationService/methods/RecommendationService:LogImpressionEvent
owner: RecommendationService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RecommendationService.yaml
source_sha256: f6481bd332aba4450fa8796cd4c5363b4433ca2bdd8fc8eae5734a5537cc56a5
member_sha256: 434f9f8ba30289704f010ae88135273fe7bd5d426346ca4e9009c92e0743991f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RecommendationService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RecommendationService:LogImpressionEvent — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RecommendationService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#recommendationservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
RecommendationService:LogImpressionEvent(impressionType: RecommendationImpressionType, itemId: string, tracingId: string, impressionEventDetails: Dictionary = nil) -> ()
```

Logs an impression event, such as a user viewing a recommended item.

This function logs an impression event, such as a user viewing a
recommended item. It requires the `itemId` and a `tracingId` to associate
the impression with the recommendation context. Details like view duration
and position can be passed in the `impressionEventDetails` dictionary to
provide more context for the recommendation engine.

Logging impressions, especially `Duration`, is critical for recommendation
configurations that rank items based on view time.

This function can only be called from the **client**.

**Note:** Only `LogImpressionEvent` calls in production actually log
impressions. Calling this function in Studio doesn't have any effect; you
can call it as many times as you want when testing.

### Parameters

**impressionType** — `RecommendationImpressionType` — [RecommendationImpressionType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RecommendationImpressionType.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The enum for the type of the impression.

**itemId** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The item ID returned from registration and
[GenerateItemListAsync](GenerateItemListAsync%20-%20method.md).

**tracingId** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The tracing ID returned from the
[GenerateItemListAsync](GenerateItemListAsync%20-%20method.md)
response. Each item has a `TracingId`.

**impressionEventDetails** — `Dictionary`

Default field: `"nil"`.

A dictionary containing the following fields:

- `Duration` &mdash; The duration of the impression in seconds.
- `Weight` &mdash; A number representing the weight of the impression.
  Default is 1.
- `ItemPosition` &mdash; The position of the item in the
  recommendation list.
- `DepartureIntent` &mdash; The `RecommendationDepartureIntent`
  indicating the user's intent when leaving a view. For example,
  `Positive` if the view is considered good.

### Returns

**Result 1** — `()`

No return value.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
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
  "LogImpressionEvent-example"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RecommendationService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RecommendationService#LogImpressionEvent) · [Exact member record](../../../Records/Members/2f9640e53ed722555f5b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
