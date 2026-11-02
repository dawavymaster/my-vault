---
title: AdService:RegisterAdOpportunityAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AdService/methods/AdService:RegisterAdOpportunityAsync
owner: AdService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AdService.yaml
source_sha256: eebcb9e2bbd330e58daadfe5e8288cec40b73d8c0520272541c9e740be44da81
member_sha256: e4d58c80a4a772403f43c8dd694133e47b3cedb25bd1400855f05450b3f7ad97
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AdService:RegisterAdOpportunityAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AdService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#adservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AdService:RegisterAdOpportunityAsync(instance: Instance, placementId: int64?) -> ()
```

Tracks how many times a user had the chance to watch a video ad and the
rate at which they actually watched the ad.

This method may only be called from a [Script](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md) with
[RunContext.Client](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RunContext.md).

Registers a [GuiButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiButton.md) for ad opportunity tracking. Once
registered, the system periodically checks whether the button is visible
and unobstructed (the topmost input-sinking element at its center point).
These visibility transitions are reported as ad opportunity impressions
and used to measure the rate at which users are presented with, and choose
to watch, rewarded video ads.

The `instance` must be a [GuiButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiButton.md) that is a descendant of a
[ScreenGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md) under [PlayerGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PlayerGui.md). If the instance is moved out of
a valid hierarchy at runtime, tracking pauses automatically and resumes
when it returns to a valid ancestor. Call
[UnregisterAdOpportunity](UnregisterAdOpportunity%20-%20method.md) to
stop tracking the instance.

### Parameters

**instance** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [GuiButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiButton.md) to track as a rewarded video ad opportunity.
Must be a descendant of a [ScreenGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md).

**placementId** — `int64?`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The ID of the placement of the rewarded video ad inside the
experience. Allows for reporting on the performance of individual ad
placements.

### Returns

**Result 1** — `()`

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
    "Monetization"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "AdService-RegisterAdOpportunityAsync"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AdService#RegisterAdOpportunityAsync) · [Exact member record](../../../Records/Members/d15a4f740ed39d8ff853.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
