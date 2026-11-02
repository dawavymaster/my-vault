---
title: Vector3Curve — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Vector3Curve.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Vector3Curve.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Vector3Curve

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Vector3Curve.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents a 3D vector curve, grouping three [FloatCurve](FloatCurve.md) instances.


Represents a 3D vector curve, grouping three [FloatCurve](FloatCurve.md) instances.
Each child [FloatCurve](FloatCurve.md) can be accessed via the
[Vector3Curve:X()](Vector3Curve.md), [Vector3Curve:Y()](Vector3Curve.md), and
[Vector3Curve:Z()](Vector3Curve.md) methods. The three axes can be sampled simultaneously
via the method [Vector3Curve:GetValueAtTime()](Vector3Curve.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

**Code Samples:** ["creating-a-vector3curve"]

## Methods

### Vector3Curve:GetValueAtTime

Returns the three [FloatCurves](FloatCurve.md) (X, Y, Z) at the passed
time argument.


Returns the three [FloatCurves](FloatCurve.md) (X, Y, Z) at the passed
time argument as an array of three numbers. If a channel curve is missing
or no key is found in the curve, the channel is evaluated as `nil`.


**Parameters**

- time (`float`): Time at which to get the value.


**Returns**

- result (`Array`): The three [FloatCurves](FloatCurve.md) (X, Y, Z) at the passed time
argument.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Vector3Curve:X

Returns the [FloatCurve](FloatCurve.md) controlling the X channel (the first child
instance of type [FloatCurve](FloatCurve.md) named `X`).


Returns the [FloatCurve](FloatCurve.md) controlling the X channel (the first child
instance of type [FloatCurve](FloatCurve.md) named `X`). If none is found, an empty
[FloatCurve](FloatCurve.md) is created.


**Returns**

- result (`FloatCurve`): The [FloatCurve](FloatCurve.md) controlling the X channel, or a newly created
empty [FloatCurve](FloatCurve.md) if none exists yet.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Vector3Curve:Y

Returns the [FloatCurve](FloatCurve.md) controlling the Y channel (the first child
instance of type [FloatCurve](FloatCurve.md) named `Y`).


Returns the [FloatCurve](FloatCurve.md) controlling the Y channel (the first child
instance of type [FloatCurve](FloatCurve.md) named `Y`). If none is found, an empty
[FloatCurve](FloatCurve.md) is created.


**Returns**

- result (`FloatCurve`): The [FloatCurve](FloatCurve.md) controlling the Y channel, or a newly created
empty [FloatCurve](FloatCurve.md) if none exists yet.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Vector3Curve:Z

Returns the [FloatCurve](FloatCurve.md) controlling the Z channel (the first child
instance of type [FloatCurve](FloatCurve.md) named `Z`).


Returns the [FloatCurve](FloatCurve.md) controlling the Z channel (the first child
instance of type [FloatCurve](FloatCurve.md) named `Z`). If none is found, an empty
[FloatCurve](FloatCurve.md) is created.


**Returns**

- result (`FloatCurve`): The [FloatCurve](FloatCurve.md) controlling the Z channel, or a newly created
empty [FloatCurve](FloatCurve.md) if none exists yet.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#vector3curve) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
