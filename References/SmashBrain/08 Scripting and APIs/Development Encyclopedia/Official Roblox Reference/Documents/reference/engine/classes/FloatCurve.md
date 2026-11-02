---
title: FloatCurve — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/FloatCurve.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FloatCurve.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FloatCurve

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FloatCurve.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A sorted list of time-value pairs that define a curve. Used to animate a
single numerical value.


An instance representing a 1D float curve encoded via a sorted list of
[FloatCurveKeys](../datatypes/FloatCurveKey.md). The shape of the interpolation curve
between two keys is determined by the [FloatCurveKey.Interpolation](../datatypes/FloatCurveKey.md)
type.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### FloatCurve.Length

Number of keys in the float curve.


Number of keys in the float curve.


**Type:** int

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Basic"]

## Methods

### FloatCurve:GetKeyAtIndex

Returns a copy of a key at a given index.


Returns a copy of a key at a given index.


**Parameters**

- index (`int`): One-based index of the key to retrieve.


**Returns**

- result (`FloatCurveKey`): Copy of the [FloatCurveKey](../datatypes/FloatCurveKey.md) stored at `index`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### FloatCurve:GetKeyIndicesAtTime

Returns the index of the last and first key of a period of time.


The first item in the returned array is the index of the last key with
time less than or equal to `time` (or the lesser of either 1 or the curve
length if no key was found). The second item in the returned array is the
index of the first key with time greater than or equal to `time` (or the
curve length if no key was found satisfying the inequality).


**Parameters**

- time (`float`): Time value to locate within the curve's sorted keys.


**Returns**

- result (`Array`): Array of two one-based indices that bracket `time`: the last key at or
before `time` and the first key at or after it.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### FloatCurve:GetKeys

Returns a copy of all the keys in the FloatCurve as a Luau array of
[FloatCurveKeys](../datatypes/FloatCurveKey.md).


Returns a copy of all the keys in the FloatCurve as a Luau array of
[FloatCurveKeys](../datatypes/FloatCurveKey.md).


**Returns**

- result (`Array`): Array of [FloatCurveKeys](../datatypes/FloatCurveKey.md).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### FloatCurve:GetValueAtTime

Samples the float curve at a given time passed as argument.


Samples the float curve at a given time passed as argument.


**Parameters**

- time (`float`): Time at which to sample the curve.


**Returns**

- result (`float?`): Value of the curve at the requested `time`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### FloatCurve:InsertKey

Adds the key passed as an argument to this curve. If a key at the same
time is found, it will be replaced.


Adds the key passed as an argument to this curve. If a key at the same
time is found, it will be replaced. In the returned array, the first value
is `true` if a key was added or `false` if a previous key was replaced;
the second value is the index at which the marker was added.


**Parameters**

- key (`FloatCurveKey`): [FloatCurveKey](../datatypes/FloatCurveKey.md) to insert.


**Returns**

- result (`Array`): (see description) .


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### FloatCurve:RemoveKeyAtIndex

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

### FloatCurve:SetKeys

Resets this curve's keys using the [FloatCurveKey](../datatypes/FloatCurveKey.md) array passed
as an argument.


Resets this curve's keys using the [FloatCurveKey](../datatypes/FloatCurveKey.md) array passed
as an argument. Keys in the `keys` array are sorted in ascending time
order before insertion, and keys at duplicated times are removed in a
stable manner.

Returns the number of keys actually inserted. Keys previously stored in
this curve are removed before the keys passed as arguments are added.


**Parameters**

- keys (`Array`): Array of [FloatCurveKeys](../datatypes/FloatCurveKey.md).


**Returns**

- result (`int`): Number of keys inserted.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#floatcurve) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
