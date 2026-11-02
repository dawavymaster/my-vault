---
title: RecommendationPreferenceType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/RecommendationPreferenceType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RecommendationPreferenceType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RecommendationPreferenceType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RecommendationPreferenceType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Identifies the type of preference action (follow, unfollow, mute, or unmute)
passed to
[LogPreferenceEvent()](../classes/RecommendationService.md).


The type of preference signal logged via
[LogPreferenceEvent](../classes/RecommendationService.md).
Preference signals capture follow, unfollow, mute, and unmute actions toward
another user, a universe, or a custom content tag, and are used by the
recommendation engine to personalize future results.


## Items

### AddFollow

The user started following the target.


**Value:** 0

### RemoveFollow

The user stopped following the target.


**Value:** 1

### AddMute

The user muted the target.


**Value:** 2

### RemoveMute

The user unmuted a previously muted target.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
