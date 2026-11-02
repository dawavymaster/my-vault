---
title: RecommendationPreferenceTargetType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/RecommendationPreferenceTargetType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RecommendationPreferenceTargetType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RecommendationPreferenceTargetType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RecommendationPreferenceTargetType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Identifies the kind of entity that a preference signal targets when logged via
[LogPreferenceEvent()](../classes/RecommendationService.md).


The kind of entity a preference signal targets when logged via
[LogPreferenceEvent](../classes/RecommendationService.md).
Determines how the `targetId` parameter is interpreted.


## Items

### User

The target is another Roblox user. The `targetId` is the user key.


**Value:** 0

### Universe

The target is a universe. The `targetId` is the universe ID as a string.


**Value:** 1

### CustomTag

The target is a custom content tag. The `targetId` is the tag string.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
