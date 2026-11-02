---
title: RecommendationImpressionType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/RecommendationImpressionType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RecommendationImpressionType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RecommendationImpressionType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RecommendationImpressionType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the outcome of rendering a recommended item, passed to
[RecommendationService:LogImpressionEvent()](../classes/RecommendationService.md) to indicate whether the
item was shown to the user.


`RecommendationImpressionType` is used as the `impressionType` argument to
[RecommendationService:LogImpressionEvent()](../classes/RecommendationService.md). It tells the Roblox
recommendation backend whether a given item was successfully rendered on the
client ([RecommendationImpressionType.View](https://create.roblox.com/docs/reference/engine/enums/RecommendationImpressionType.md%29) or whether a rendering error
prevented the user from seeing it
([RecommendationImpressionType.NotViewable](https://create.roblox.com/docs/reference/engine/enums/RecommendationImpressionType.md%29). The backend uses
`NotViewable` as a negative signal when ranking future recommendations.


## Items

### View

A complete view of the item.


**Value:** 0

### NotViewable

The item has failed to render.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
