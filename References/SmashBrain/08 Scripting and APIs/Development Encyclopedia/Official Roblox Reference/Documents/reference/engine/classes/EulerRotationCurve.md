---
title: EulerRotationCurve — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/EulerRotationCurve.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EulerRotationCurve.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# EulerRotationCurve

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EulerRotationCurve.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents a 3D rotation curve through a group of three
[FloatCurves](FloatCurve.md).


A **EulerRotationCurve** represents a 3D rotation curve through a group of
three [FloatCurves](FloatCurve.md). The rotation is decomposed in three
Euler angles channels that can be accessed via [EulerRotationCurve:X()](EulerRotationCurve.md),
[EulerRotationCurve:Y()](EulerRotationCurve.md), and [EulerRotationCurve:Z()](EulerRotationCurve.md). The three
axes can be sampled simultaneously via
[EulerRotationCurve:GetAnglesAtTime()](EulerRotationCurve.md), returning the three Euler angles
as a [Vector3](../datatypes/Vector3.md). Similarly,
[EulerRotationCurve:GetRotationAtTime()](EulerRotationCurve.md) samples all channels
simultaneously but returns a [CFrame](../datatypes/CFrame.md) rotated by `X`, `Y`, and `Z`
according to the specified rotation order.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### EulerRotationCurve.RotationOrder

Euler angles rotation order.


Euler angles rotation order


**Type:** RotationOrder

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

## Methods

### EulerRotationCurve:GetAnglesAtTime

Samples the three [FloatCurves](FloatCurve.md) (`X`, `Y`, `Z`) at the
passed `time` argument and returns the result as three Euler angles.


Samples the three [FloatCurves](FloatCurve.md) (`X`, `Y`, `Z`) at the
passed `time` argument and returns the result as three Euler angles. If a
channel curve is missing or no key is found in the curve, the channel is
evaluated as `nil`.


**Parameters**

- time (`float`): The time, in seconds, at which to sample the three channel curves.


**Returns**

- result (`Array`): An array of three values holding the sampled `X`, `Y`, and `Z` Euler
angles; any channel whose curve is missing or has no key at `time` is
returned as `nil`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### EulerRotationCurve:GetRotationAtTime

Samples the [EulerRotationCurve](EulerRotationCurve.md) at a given `time` and returns the
corresponding rotation.


Samples the [EulerRotationCurve](EulerRotationCurve.md) at a given `time` and returns the
corresponding rotation. Empty Euler angles channels are interpreted as
zero.


**Parameters**

- time (`float`): The time, in seconds, at which to sample the curve.


**Returns**

- result (`CFrame`): A [CFrame](../datatypes/CFrame.md) whose rotation is composed from the `X`, `Y`, and
`Z` Euler angles sampled at `time`, applied in the order given by
[EulerRotationCurve.RotationOrder](EulerRotationCurve.md); empty channels are treated
as zero.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### EulerRotationCurve:X

Returns the [FloatCurve](FloatCurve.md) controlling the `X` Euler angle channel.


Returns the [FloatCurve](FloatCurve.md) controlling the `X` Euler angle channel. It
is the first child instance of type [FloatCurve](FloatCurve.md) named `X`. If none
is found, an empty [FloatCurve](FloatCurve.md) is created.


**Returns**

- result (`FloatCurve`): The [FloatCurve](FloatCurve.md) controlling the `X` Euler angle channel.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### EulerRotationCurve:Y

Returns the [FloatCurve](FloatCurve.md) controlling the `Y` Euler angle channel.


Returns the [FloatCurve](FloatCurve.md) controlling the `Y` Euler angle channel. It
is the first child instance of type [FloatCurve](FloatCurve.md) named `Y`. If none
is found, an empty [FloatCurve](FloatCurve.md) is created.


**Returns**

- result (`FloatCurve`): The [FloatCurve](FloatCurve.md) controlling the `Y` Euler angle channel.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### EulerRotationCurve:Z

Returns the [FloatCurve](FloatCurve.md) controlling the `Z` Euler angle channel.


Returns the [FloatCurve](FloatCurve.md) controlling the `Z` Euler angle channel. It
is the first child instance of type [FloatCurve](FloatCurve.md) named `Z`. If none
is found, an empty [FloatCurve](FloatCurve.md) is created.


**Returns**

- result (`FloatCurve`): The [FloatCurve](FloatCurve.md) controlling the `Z` Euler angle channel.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#eulerrotationcurve) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
