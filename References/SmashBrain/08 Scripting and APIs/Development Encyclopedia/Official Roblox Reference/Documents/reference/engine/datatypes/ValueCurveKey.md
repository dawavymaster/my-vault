---
title: ValueCurveKey — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/ValueCurveKey.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/ValueCurveKey.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ValueCurveKey

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/ValueCurveKey.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A time-value pair used with [ValueCurve](../classes/ValueCurve.md) instances.


A time-value pair used with [ValueCurve](../classes/ValueCurve.md) instances.

The [Interpolation](ValueCurveKey.md) property dictates the
interpolation mode for the segment started by this key and ended by the next
key on the curve. Each segment may use a different interpolation mode.

The [LeftTangent](ValueCurveKey.md) and
[RightTangent](ValueCurveKey.md) properties apply to the
cubic interpolation mode and define the desired tangent (slope) at the key.
Different left and right values can be used to encode discontinuities in slope
at the key. Attempting to set a
[RightTangent](ValueCurveKey.md) value on a key that doesn't
use the cubic interpolation mode will result in a runtime error. It is
possible to set the [LeftTangent](ValueCurveKey.md) property
on any key, as it will be used should the preceding segment use cubic
interpolation.


## Constructors

### ValueCurveKey.new

Returns a new [ValueCurveKey](ValueCurveKey.md) from the given time and value.


Creates a new [ValueCurveKey](ValueCurveKey.md) at a given time and value.
[LeftTangent](ValueCurveKey.md) and
[RightTangent](ValueCurveKey.md) are left uninitialized
and, if not initialized, tangent values of '0' will be used when
evaluating the curve.


**Parameters**

- time (`number`): Time at which to create the new [ValueCurveKey](ValueCurveKey.md).


- value (`any`): Value of the new [ValueCurveKey](ValueCurveKey.md).


- Interpolation (`KeyInterpolationMode`): The interpolation mode for the curve segment starting at this key.
Defaults to [KeyInterpolationMode.Constant](../enums/KeyInterpolationMode.md) if omitted.


## Properties

### ValueCurveKey.Interpolation

The key interpolation mode for the segment started by this
[ValueCurveKey](ValueCurveKey.md).


Specifies the interpolation mode used for the curve segment that begins at
this key and ends at the next key on the [ValueCurve](../classes/ValueCurve.md). Each segment
of the curve can use a different interpolation mode. The default value is
[KeyInterpolationMode.Constant](../enums/KeyInterpolationMode.md).

The available modes are:

- **Constant** — the segment holds the value of this key until the next
  key.
- **Linear** — the segment linearly interpolates between this key's value
  and the next key's value.
- **Cubic** — the segment uses a cubic Hermite spline defined by this
  key's [RightTangent](ValueCurveKey.md) and the next
  key's [LeftTangent](ValueCurveKey.md).

Not all value types support Linear or Cubic interpolation. Non-numerical
types such as strings, booleans, and enums revert to Constant
interpolation regardless of this setting.

Changing this property to a non-cubic mode automatically clears the
[RightTangent](ValueCurveKey.md) of this key, because
only cubic segments use a right tangent.


**Type:** KeyInterpolationMode

### ValueCurveKey.Time

The time position of this [ValueCurveKey](ValueCurveKey.md).


The time position of this [ValueCurveKey](ValueCurveKey.md) along the curve.
Defaults to `0`. Keys within a [ValueCurve](../classes/ValueCurve.md) are stored sorted by
their time values; the time determines where in the animation timeline
this key's value applies.


**Type:** number

### ValueCurveKey.Value

The value of this [ValueCurveKey](ValueCurveKey.md).


The value stored in this [ValueCurveKey](ValueCurveKey.md). Defaults to `nil`. Can
hold any supported Luau type, including numbers, booleans, strings,
[Vector2](Vector2.md), [Vector3](Vector3.md), [CFrame](CFrame.md),
[UDim](UDim.md), [UDim2](UDim2.md), [NumberRange](NumberRange.md),
[NumberSequence](NumberSequence.md), [ColorSequence](ColorSequence.md), and enums. All keys
on a single [ValueCurve](../classes/ValueCurve.md) must hold values of the same type;
attempting to insert a key whose value type differs from existing keys
produces an error.


**Type:** any

### ValueCurveKey.RightTangent

The tangent to the right of this [ValueCurveKey](ValueCurveKey.md).


The outgoing tangent (slope) at this key, used when the
[Interpolation](ValueCurveKey.md) is
[KeyInterpolationMode.Cubic](../enums/KeyInterpolationMode.md). Defaults to `nil` (unset); when unset,
an effective tangent of `0` is used during curve evaluation. Attempting to
set this property on a key whose interpolation mode is not Cubic throws a
runtime error. This property is automatically cleared when
[Interpolation](ValueCurveKey.md) is changed to a
non-cubic mode.


**Type:** number

### ValueCurveKey.LeftTangent

The tangent to the left of this [ValueCurveKey](ValueCurveKey.md).


The incoming tangent (slope) at this key, used when the preceding segment
uses [KeyInterpolationMode.Cubic](../enums/KeyInterpolationMode.md) interpolation. Defaults to `nil`
(unset); when unset, an effective tangent of `0` is used during curve
evaluation. Unlike [RightTangent](ValueCurveKey.md),
this property can be set on any key regardless of its own interpolation
mode, because it defines the slope at the endpoint of the preceding cubic
segment.


**Type:** number

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#valuecurvekey) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
