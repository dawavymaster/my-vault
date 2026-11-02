---
title: RecommendationItemVisibility — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/RecommendationItemVisibility.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RecommendationItemVisibility.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RecommendationItemVisibility

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RecommendationItemVisibility.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls whether a registered recommendation item is publicly discoverable or
restricted to private access.


Controls whether a recommendation item registered via
[RecommendationService:RegisterItemAsync()](../classes/RecommendationService.md) or updated via
[RecommendationService:UpdateItemAsync()](../classes/RecommendationService.md) is publicly discoverable by
the recommendation system or kept private. Pass the desired value in the
`Visibility` field of the request dictionary.


## Items

### Private

The recommendation item is not surfaced to other players by the
recommendation system.


**Value:** 0

### Public

The recommendation item is discoverable and may be surfaced to other
players by the recommendation system.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
