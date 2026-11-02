---
title: CompositeValueCurve — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/CompositeValueCurve.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CompositeValueCurve.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CompositeValueCurve

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CompositeValueCurve.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An animation curve that groups child [FloatCurves](FloatCurve.md) which each
animate a different component of a non-unary value.


An animation curve that groups child [FloatCurves](FloatCurve.md) which each
animate a different component of a non-unary value. The
[CurveType](CompositeValueCurve.md) property specifies the type of
value to be animated and, depending on this value, differently named children
are used to drive the animation of the components of the value.

As follows are the names of the child curves that drive the animation for each
possible [CompositeValueCurveType](../enums/CompositeValueCurveType.md) value for
[CurveType](CompositeValueCurve.md):

- [ColorRGB](../enums/CompositeValueCurveType.md): { `"R"`, `"G"`, `"B"` }
- [ColorHSV](../enums/CompositeValueCurveType.md): { `"H"`, `"S"`, `"V"` }
- [NumberRange](../enums/CompositeValueCurveType.md): { `"Min"`, `"Max"` }
- [Rect](../enums/CompositeValueCurveType.md): { `"MinX"`, `"MaxX"`, `"MinY"`,
  `"MaxY"` }
- [UDim](../enums/CompositeValueCurveType.md): { `"Scale"`, `"Offset"` }
- [UDim2](../enums/CompositeValueCurveType.md): { `"ScaleX"`, `"OffsetX"`,
  `"ScaleY"`, `"OffsetY"` }
- [Vector2](../enums/CompositeValueCurveType.md): { `"X"`, `"Y"`}
- [Vector3](../enums/CompositeValueCurveType.md): { `"X"`, `"Y"`, `"Z"` }

The children that drive the animation can be accessed via the
[GetComponentCurves()](CompositeValueCurve.md) method
which returns an array of curves in the order specified above. The value of
the curve at a given time in the animation may be sampled by the
[GetValueAtTime()](CompositeValueCurve.md) method.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### CompositeValueCurve.CurveType

The type of value animated by this [CompositeValueCurve](CompositeValueCurve.md).


The type of value animated by this [CompositeValueCurve](CompositeValueCurve.md). See
[CompositeValueCurveType](../enums/CompositeValueCurveType.md) for options.


**Type:** CompositeValueCurveType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

## Methods

### CompositeValueCurve:GetComponentCurves

Returns the child curves with the given names for the
[CurveType](CompositeValueCurve.md) of this
[CompositeValueCurve](CompositeValueCurve.md).


This method returns the child curves with the given names for the
[CurveType](CompositeValueCurve.md) of this
[CompositeValueCurve](CompositeValueCurve.md), in the order given by the list of child
curves outlined at the top of this page. Any curve that does not exist
prior to calling this method will be created and added as a child with the
appropriate name. That new curve will be an empty [FloatCurve](FloatCurve.md).


**Returns**

- result (`List<FloatCurve>`): An array of the child [FloatCurve](FloatCurve.md) instances that drive the
components of the animated value, in the order listed at the top of
this page. Any expected child curve that does not yet exist is created
as an empty [FloatCurve](FloatCurve.md) and included in the result.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### CompositeValueCurve:GetValueAtTime

Returns the sampled animated value at the passed `time` argument.


This method returns the sampled animated value at the passed `time`
argument. The type of the returned value will match that specified by the
[CurveType](CompositeValueCurve.md) property.

If any child curve is missing from the children of the curve, the
corresponding value in the returned property will be `0`. For example, if
a curve has a [CurveType](CompositeValueCurve.md) of
[CompositeValueCurveType.ColorRGB](../enums/CompositeValueCurveType.md) but only one [FloatCurve](FloatCurve.md)
child named `"G"`, then the returned [FloatCurve](FloatCurve.md) will have values
of `0` for `"R"` and `"B"`, but the `"G"` value will be sampled from the
child curve.


**Parameters**

- time (`float`): Time at which to get the value.


**Returns**

- result (`Variant`): The value of the curve at the passed time.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#compositevaluecurve) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
