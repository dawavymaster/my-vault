---
title: RecommendationService:LogPreferenceEvent — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RecommendationService/methods/RecommendationService:LogPreferenceEvent
owner: RecommendationService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RecommendationService.yaml
source_sha256: f6481bd332aba4450fa8796cd4c5363b4433ca2bdd8fc8eae5734a5537cc56a5
member_sha256: be8d6d45c74162f34032158339391f068961bbe791bb801d5da1514e7e7b5b73
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RecommendationService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RecommendationService:LogPreferenceEvent — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RecommendationService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#recommendationservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
RecommendationService:LogPreferenceEvent(preferenceType: RecommendationPreferenceType, targetType: RecommendationPreferenceTargetType, targetId: string, tracingId: string, itemId: string) -> ()
```

Logs a user preference signal, such as follow or mute, toward a user,
universe, or custom content tag.

This function logs a user preference signal, such as follow, unfollow,
mute, or unmute, directed at another user, a universe, or a custom content
tag. It requires a `preferenceType`, a `targetType`, and a `targetId`
whose format depends on the target type: the user key for
[User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RecommendationPreferenceTargetType.md), the universe ID as a
string for [Universe](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RecommendationPreferenceTargetType.md), or
the tag string for
[CustomTag](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RecommendationPreferenceTargetType.md). When the
preference originates from a recommendation card served by
[GenerateItemListAsync](GenerateItemListAsync%20-%20method.md),
pass the card's `tracingId` and `itemId` to correlate the event with the
recommendation context; otherwise pass empty strings for both.

Logging preferences helps the recommendation engine personalize future
results across every recommendation surface, not just item feeds.

This function can only be called from the **client**.

**Note:** Only `LogPreferenceEvent` calls in production actually log
preferences. Calling this function in Studio doesn't have any effect; you
can call it as many times as you want when testing.

### Parameters

**preferenceType** — `RecommendationPreferenceType` — [RecommendationPreferenceType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RecommendationPreferenceType.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The enum for the type of preference.

**targetType** — `RecommendationPreferenceTargetType` — [RecommendationPreferenceTargetType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RecommendationPreferenceTargetType.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The enum for the type of target.

**targetId** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The identifier of the preference target. The format depends on
`targetType`.

**tracingId** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The tracing ID returned from the
[GenerateItemListAsync](GenerateItemListAsync%20-%20method.md)
response. Pass an empty string if the preference originates outside a
recommendation feed.

**itemId** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The item ID returned from the
[GenerateItemListAsync](GenerateItemListAsync%20-%20method.md)
response. Pass an empty string if the preference originates outside a
recommendation feed.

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

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RecommendationService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RecommendationService#LogPreferenceEvent) · [Exact member record](../../../Records/Members/76453628a3fdff7cc207.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
