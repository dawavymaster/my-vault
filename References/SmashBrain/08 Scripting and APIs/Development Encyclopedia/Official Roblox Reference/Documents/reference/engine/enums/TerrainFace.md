---
title: TerrainFace — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TerrainFace.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TerrainFace.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TerrainFace

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TerrainFace.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Identifies which face direction of a terrain voxel a [TerrainDetail](../classes/TerrainDetail.md)
object overrides.


Identifies which face direction of a terrain voxel a [TerrainDetail](../classes/TerrainDetail.md)
object targets. Terrain renders its top (+Y), side (horizontal), and bottom
(-Y) faces independently; this enum lets each [TerrainDetail](../classes/TerrainDetail.md) child of a
[MaterialVariant](../classes/MaterialVariant.md) declare which of those three surfaces it overrides.


## Items

### Top

The top (+Y) face of a terrain voxel.


**Value:** 0

### Side

The horizontal (side) faces of a terrain voxel, perpendicular to the Y
axis.


**Value:** 1

### Bottom

The bottom (-Y) face of a terrain voxel.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
