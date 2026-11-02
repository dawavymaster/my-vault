---
title: CompositeValueCurveType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CompositeValueCurveType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CompositeValueCurveType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CompositeValueCurveType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CompositeValueCurveType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the type of value animated by a [CompositeValueCurve](../classes/CompositeValueCurve.md).


Describes the type of value animated by a [CompositeValueCurve](../classes/CompositeValueCurve.md).


## Items

### ColorRGB

The [CompositeValueCurve](../classes/CompositeValueCurve.md) will animate children of type
[FloatCurve](../classes/FloatCurve.md) named `"R"`, `"G"`, and `"B"` to animate the
corresponding components of the [Color3](../datatypes/Color3.md) value returned by the
method [CompositeValueCurve:GetValueAtTime()](../classes/CompositeValueCurve.md).


**Value:** 0

### ColorHSV

The [CompositeValueCurve](../classes/CompositeValueCurve.md) will animate children of type
[FloatCurve](../classes/FloatCurve.md) named `"H"`, `"S"`, and `"V"` to animate hue,
saturation, and value of a color that will be converted to RGB before
returning a [Color3](../datatypes/Color3.md) value from the method
[CompositeValueCurve:GetValueAtTime()](../classes/CompositeValueCurve.md).


**Value:** 1

### NumberRange

The [CompositeValueCurve](../classes/CompositeValueCurve.md) will animate children of type
[FloatCurve](../classes/FloatCurve.md) named `"Min"` and `"Max"` to animate the corresponding
components of the [NumberRange](../datatypes/NumberRange.md) value returned by the method
[CompositeValueCurve:GetValueAtTime()](../classes/CompositeValueCurve.md).


**Value:** 2

### Rect

The [CompositeValueCurve](../classes/CompositeValueCurve.md) will animate children of type
[FloatCurve](../classes/FloatCurve.md) named `"MinX"`, `"MaxX"`, `"MinY"`, and `"MaxY"` to
animate the corresponding components of the [Rect](../datatypes/Rect.md) value returned
by the method [CompositeValueCurve:GetValueAtTime()](../classes/CompositeValueCurve.md).


**Value:** 3

### UDim

The [CompositeValueCurve](../classes/CompositeValueCurve.md) will animate children of type
[FloatCurve](../classes/FloatCurve.md) named `"Scale"` and `"Offset"` to animate the
corresponding components of the [UDim](../datatypes/UDim.md) value returned by the
method [CompositeValueCurve:GetValueAtTime()](../classes/CompositeValueCurve.md).


**Value:** 4

### UDim2

The [CompositeValueCurve](../classes/CompositeValueCurve.md) will animate children of type
[FloatCurve](../classes/FloatCurve.md) named `"ScaleX"`, `"OffsetX"`, `"ScaleY"`, and
`"OffsetY"` to animate the corresponding components of the
[UDim2](../datatypes/UDim2.md) value returned by the method
[CompositeValueCurve:GetValueAtTime()](../classes/CompositeValueCurve.md).


**Value:** 5

### Vector2

The [CompositeValueCurve](../classes/CompositeValueCurve.md) will animate children of type
[FloatCurve](../classes/FloatCurve.md) named `"X"` and `"Y"` to animate the corresponding
components of the [Vector2](../datatypes/Vector2.md) value returned by the method
[CompositeValueCurve:GetValueAtTime()](../classes/CompositeValueCurve.md).


**Value:** 6

### Vector3

The [CompositeValueCurve](../classes/CompositeValueCurve.md) will animate children of type
[FloatCurve](../classes/FloatCurve.md) named `"X"`, `"Y"`, and `"Z"` to animate the
corresponding components of the [Vector3](../datatypes/Vector3.md) value returned by the
method [CompositeValueCurve:GetValueAtTime()](../classes/CompositeValueCurve.md).


**Value:** 7

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
