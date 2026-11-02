---
title: TeamCreateErrorState — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TeamCreateErrorState.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TeamCreateErrorState.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TeamCreateErrorState

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TeamCreateErrorState.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates the outcome of a Team Create place-upload attempt, as reported by
the `TeamCreateErrorStatus` event on `TeamCreatePublishService`.


`TeamCreateErrorState` is fired as the `result` argument of
`TeamCreatePublishService.TeamCreateErrorStatus` after each Team Create
auto-save or publish attempt. Studio clients use this value to update status
indicators and surface warnings or errors to collaborators. Values reflect the
outcome of serializing the place and comparing its size against the configured
thresholds.


## Items

### PlaceSizeTooLarge

The serialized place size has exceeded the hard upload limit and the save
was aborted.


**Value:** 0

### PlaceSizeApproachingLimit

The serialized place size has reached or exceeded the public warning
threshold but is still below the hard upload limit.


**Value:** 1

### PlaceUploadFailing

Repeated upload attempts have failed due to HTTP or network errors, and
the consecutive-failure count has reached the configured warning
threshold.


**Value:** 2

### NoError

The place serialized and uploaded successfully with no size-limit issues
detected.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
