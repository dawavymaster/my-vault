---
title: RotationCurve — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/RotationCurve.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RotationCurve.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RotationCurve

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RotationCurve.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents a sequence of rotations and the interpolation curve between them.


This class holds a sorted list of
[RotationCurveKeys](../datatypes/RotationCurveKey.md) that represent a sequence of
rotations. The shape of the interpolation curve between two keys is determined
by the [RotationCurveKey.Interpolation](../datatypes/RotationCurveKey.md) type.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### RotationCurve.Length

Number of rotation keys in this curve.


Number of rotation keys in this curve.


**Type:** int

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Basic"]

## Methods

### RotationCurve:GetKeyAtIndex

Returns a copy of a key at a given index.


Returns a copy of a key at a given index.


**Parameters**

- index (`int`): Index of the key to return.


**Returns**

- result (`RotationCurveKey`): Copy of the [RotationCurveKey](../datatypes/RotationCurveKey.md) stored at `index`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### RotationCurve:GetKeyIndicesAtTime

Returns the index of the last and first key of a period of time.


The first item in the returned array is the index of the last key with
time less than or equal to `time` (or the lesser of either 1 or the curve
length if no key was found). The second item in the returned array is the
index of the first key with time greater than or equal to `time` (or the
curve length if no key was found satisfying the inequality).


**Parameters**

- time (`float`): Time to look up within the curve.


**Returns**

- result (`Array`): Array with the indices of the keys that bracket `time`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### RotationCurve:GetKeys

Returns a copy of all the keys in the rotation curve as a Luau array of
[RotationCurveKeys](../datatypes/RotationCurveKey.md).


Returns a copy of all the keys in the rotation curve as a Luau array of
[RotationCurveKeys](../datatypes/RotationCurveKey.md).


**Returns**

- result (`Array`): Array of [RotationCurveKeys](../datatypes/RotationCurveKey.md).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### RotationCurve:GetValueAtTime

Samples the rotation curve at a given time and returns the corresponding
rotation as a [CFrame](../datatypes/CFrame.md).


Samples the rotation curve at a given time and returns the corresponding
rotation as a [CFrame](../datatypes/CFrame.md). Empty rotation curves are evaluated as
[CFrame.identity](../datatypes/CFrame.md).


**Parameters**

- time (`float`): Time at which to sample the curve.


**Returns**

- result (`CFrame?`): Value of the curve at the requested `time`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### RotationCurve:InsertKey

Adds the key passed as an argument to this curve. If a key at the same
time is found, it will be replaced.


Adds the key passed as an argument to this curve. If a key at the same
time is found, it will be replaced. In the returned array, the first value
is `true` if a key was added or `false` if a previous key was replaced;
the second value is the index at which the marker was added.


**Parameters**

- key (`RotationCurveKey`): [RotationCurveKey](../datatypes/RotationCurveKey.md) to insert.


**Returns**

- result (`Array`): (see description) .


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### RotationCurve:RemoveKeyAtIndex

Removes a given number of keys starting from a given index.


Removes a given number (`count`) of keys starting from the `startingIndex`
index and returns the number of keys that were removed.


**Parameters**

- startingIndex (`int`): Starting index from which to remove keys.


- count (`int`): Number of keys to remove.


**Returns**

- result (`int`): Number of keys removed.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### RotationCurve:SetKeys

Resets this curve's keys using the [RotationCurveKey](../datatypes/RotationCurveKey.md) array
passed as an argument.


Resets this curve's keys using the [RotationCurveKey](../datatypes/RotationCurveKey.md) array
passed as an argument. Keys in the `keys` array are sorted in ascending
time order before insertion, and keys at duplicated times are removed in a
stable manner.

Returns the number of keys actually inserted. Keys previously stored in
this curve are removed before the keys passed as arguments are added.


**Parameters**

- keys (`Array`): Array of [RotationCurveKeys](../datatypes/RotationCurveKey.md).


**Returns**

- result (`int`): Number of keys inserted.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#rotationcurve) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
