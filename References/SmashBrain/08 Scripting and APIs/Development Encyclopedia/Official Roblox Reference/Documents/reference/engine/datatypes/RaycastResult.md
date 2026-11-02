---
title: RaycastResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/RaycastResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RaycastResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RaycastResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RaycastResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Stores results from a raycast operation.


The [RaycastResult](RaycastResult.md) data type stores the result of a successful
raycasting operation performed by [WorldRoot:Raycast()](../classes/WorldRoot.md). It contains the
properties listed below.

This object should not be confused with the similarly-named
[RaycastParams](RaycastParams.md) which is used to perform a raycast.


## Properties

### RaycastResult.Distance

The distance between the ray origin and the intersection point.


The distance between the ray origin and the intersection point.


**Type:** number

### RaycastResult.Instance

The [BasePart](../classes/BasePart.md) or [Terrain](../classes/Terrain.md) cell that the ray intersected.


The [BasePart](../classes/BasePart.md) or [Terrain](../classes/Terrain.md) cell that the ray intersected.


**Type:** BasePart

### RaycastResult.Material

The [Material](../enums/Material.md) at the intersection point.


The [Material](../enums/Material.md) at the intersection point. For normal parts this is
the [BasePart.Material](../classes/BasePart.md); for [Terrain](../classes/Terrain.md) this can vary depending
on terrain data.


**Type:** Material

### RaycastResult.Position

The world space point at which the intersection occurred.


The world space point at which the intersection occurred, usually a point
directly on the surface of the [BasePart](../classes/BasePart.md) or [Terrain](../classes/Terrain.md) cell.


**Type:** Vector3

### RaycastResult.Normal

The normal vector of the intersected face.


The normal vector of the intersected face.


**Type:** Vector3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#raycastresult) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
