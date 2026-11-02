---
title: Path2DControlPoint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/Path2DControlPoint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Path2DControlPoint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Path2DControlPoint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Path2DControlPoint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Stores the info for a single control point used with the [Path2D](../classes/Path2D.md)
instance.


The `Path2DControlPoint` data type represents a single control point used with
the [Path2D](../classes/Path2D.md) instance.


## Constructors

### Path2DControlPoint.new

Returns an empty [Path2DControlPoint](Path2DControlPoint.md).


Returns an empty [Path2DControlPoint](Path2DControlPoint.md).


### Path2DControlPoint.new

Returns a [Path2DControlPoint](Path2DControlPoint.md) with only the position set.


Returns a [Path2DControlPoint](Path2DControlPoint.md) with the position set. This
constructor will set the tangents to default [UDim2](UDim2.md) values.


**Parameters**

- Position (`UDim2`): The [UDim2](UDim2.md) position of the control point.


### Path2DControlPoint.new

Returns a [Path2DControlPoint](Path2DControlPoint.md) with the position, left tangent,
and right tangent set.


Returns a [Path2DControlPoint](Path2DControlPoint.md) with the position, left tangent,
and right tangent set.


**Parameters**

- Position (`UDim2`): The [UDim2](UDim2.md) position of the control point.


- Left Tangent (`UDim2`): The [UDim2](UDim2.md) left tangent of the control point.


- Right Tangent (`UDim2`): The [UDim2](UDim2.md) right tangent of the control point.


## Properties

### Path2DControlPoint.Position

The position of the [Path2DControlPoint](Path2DControlPoint.md).


The position of the [Path2DControlPoint](Path2DControlPoint.md) relative to the path's
container.


**Type:** UDim2

### Path2DControlPoint.LeftTangent

The left tangent of the [Path2DControlPoint](Path2DControlPoint.md).


The left tangent of the [Path2DControlPoint](Path2DControlPoint.md).


**Type:** UDim2

### Path2DControlPoint.RightTangent

The right tangent of the [Path2DControlPoint](Path2DControlPoint.md).


The right tangent of the [Path2DControlPoint](Path2DControlPoint.md).


**Type:** UDim2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#path2dcontrolpoint) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
