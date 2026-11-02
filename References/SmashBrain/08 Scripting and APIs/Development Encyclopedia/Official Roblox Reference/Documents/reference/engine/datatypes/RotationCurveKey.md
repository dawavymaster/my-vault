---
title: RotationCurveKey — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/RotationCurveKey.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RotationCurveKey.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RotationCurveKey

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RotationCurveKey.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A time-value pair used with [RotationCurve](../classes/RotationCurve.md) instances.


A time-value pair used with [RotationCurve](../classes/RotationCurve.md) instances.

The [Interpolation](RotationCurveKey.md) property dictates
the interpolation mode for the segment started by this key and ended by the
next key on the curve. Each segment may use a different interpolation mode.

The [LeftTangent](RotationCurveKey.md) and
[RightTangent](RotationCurveKey.md) properties apply to the
cubic interpolation mode and define the desired tangent (slope) at the key.
Different left and right values can be used to encode discontinuities in slope
at the key. Attempting to set a
[RightTangent](RotationCurveKey.md) value on a key that
doesn't use the cubic interpolation mode will result in a runtime error. It is
possible to set the [LeftTangent](RotationCurveKey.md)
property on any key, as it will be used should the preceding segment use cubic
interpolation.


## Constructors

### RotationCurveKey.new

Returns a new [RotationCurveKey](RotationCurveKey.md) at a given time with a given
[CFrame](CFrame.md).


Creates a new [RotationCurveKey](RotationCurveKey.md) at a given time with a given
[CFrame](CFrame.md). [LeftTangent](RotationCurveKey.md) and
[RightTangent](RotationCurveKey.md) are left
uninitialized and, if not initialized, tangent values of 0 will be used
when evaluating the curve.


**Parameters**

- time (`number`): Time at which to create the new [RotationCurveKey](RotationCurveKey.md).


- cframe (`CFrame`): [CFrame](CFrame.md) of the new [RotationCurveKey](RotationCurveKey.md).


- Interpolation (`KeyInterpolationMode`): The interpolation mode for the segment started by this key. Defaults
to [KeyInterpolationMode.Cubic](../enums/KeyInterpolationMode.md).


## Properties

### RotationCurveKey.Interpolation

The key interpolation mode for the segment started by this
[RotationCurveKey](RotationCurveKey.md).


Defines the interpolation mode used for the curve segment that begins at
this key and ends at the next key. Possible values are
[KeyInterpolationMode.Constant](../enums/KeyInterpolationMode.md) (holds the key's value until the next
key), [KeyInterpolationMode.Linear](../enums/KeyInterpolationMode.md) (linearly interpolates between
this key and the next using spherical linear interpolation), and
[KeyInterpolationMode.Cubic](../enums/KeyInterpolationMode.md) (uses a cubic hermite spline shaped by
[RightTangent](RotationCurveKey.md) and the next key's
[LeftTangent](https://create.roblox.com/docs/reference/engine/datatypes/RotationCurveKey.md%29). Defaults to
[KeyInterpolationMode.Cubic](../enums/KeyInterpolationMode.md).

Setting this property to a non-cubic mode automatically clears
[RightTangent](RotationCurveKey.md) (because tangent
slope is only meaningful in cubic segments).


**Type:** KeyInterpolationMode

### RotationCurveKey.Time

The time position of this [RotationCurveKey](RotationCurveKey.md).


The time position of this [RotationCurveKey](RotationCurveKey.md) along the curve's
timeline, in seconds. Keys within a [RotationCurve](../classes/RotationCurve.md) are kept sorted
by ascending time; inserting a key at the same time as an existing key
replaces the existing key. Defaults to `0`.


**Type:** number

### RotationCurveKey.Value

The [CFrame](CFrame.md) value of this [RotationCurveKey](RotationCurveKey.md).


The rotation stored at this key, represented as a [CFrame](CFrame.md). Only
the rotational component of the CFrame is used; the positional component
is ignored. Defaults to [CFrame.identity](CFrame.md).


**Type:** CFrame

### RotationCurveKey.RightTangent

The tangent to the right of this [RotationCurveKey](RotationCurveKey.md).


The outgoing tangent (slope) at this key, controlling the shape of the
cubic segment that extends toward the next key. Defaults to `0`. This
property can only be set when
[Interpolation](RotationCurveKey.md) is
[KeyInterpolationMode.Cubic](../enums/KeyInterpolationMode.md); attempting to set it on a key with a
different interpolation mode raises a runtime error. Returns `nil` if the
tangent has not been explicitly assigned.


**Type:** number

### RotationCurveKey.LeftTangent

The tangent to the left of this [RotationCurveKey](RotationCurveKey.md).


The incoming tangent (slope) at this key, controlling the shape of the
cubic segment arriving from the previous key. Defaults to `0`. Unlike
[RightTangent](RotationCurveKey.md), this property can
be set on a key regardless of its own interpolation mode, because the
preceding segment may use cubic interpolation and needs a defined slope at
its endpoint. Returns `nil` if the tangent has not been explicitly
assigned.


**Type:** number

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#rotationcurvekey) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
