---
title: LocationType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/LocationType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/LocationType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# LocationType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/LocationType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies how `HeatmapService` determines a player's representative world
position for heatmap data collection.


Controls which point in 3D space is sampled as a player's location when
`HeatmapService` records positional heatmap events. The value is stored per
[Player](../classes/Player.md) and defaults to [LocationType.Character](LocationType.md). See the items
below for each sampling mode.


## Items

### Character

Use the player's character model world position as the heatmap location
(default).


**Value:** 0

### Camera

Use the current workspace camera's world position as the player's heatmap
location.


**Value:** 1

### ObjectPosition

Use the world position of a configured target object as the player's
heatmap location.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
