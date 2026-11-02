---
title: ExperienceEventStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ExperienceEventStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ExperienceEventStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ExperienceEventStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ExperienceEventStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the lifecycle state of a Roblox experience event as returned by
[SocialService](../classes/SocialService.md).


Describes the lifecycle state of a Roblox experience event.
[SocialService:GetExperienceEventAsync()](../classes/SocialService.md) and
[SocialService:GetUpcomingExperienceEventsAsync()](../classes/SocialService.md) return event
dictionaries whose `Status` field is a value of this enum, derived from the
`eventStatus` field in the virtual-events API response.
`GetUpcomingExperienceEventsAsync()` filters out events whose status is
`Cancelled`, `Moderated`, or `Unpublished`, so only `Active` events appear in
that list.


## Items

### Active

The event is currently published and available.


**Value:** 0

### Cancelled

The event has been cancelled and will not occur.


**Value:** 1

### Moderated

The event has been removed by moderation.


**Value:** 2

### Unpublished

The event has been unpublished by the creator.


**Value:** 3

### Unknown

The event status could not be determined.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
