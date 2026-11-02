---
title: ValueCurve — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ValueCurve.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ValueCurve.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ValueCurve

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ValueCurve.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A sorted list of time-value pairs that define a curve. Used to animate any
type of value.


An instance representing a 1D value curve encoded via a sorted list of
[ValueCurveKeys](../datatypes/ValueCurveKey.md). The shape of the interpolation curve
between two keys is determined by the [ValueCurveKey.Interpolation](../datatypes/ValueCurveKey.md)
type.

Not all value types (for example, strings and other non-numerical types) may
perform [Linear](../enums/KeyInterpolationMode.md) or
[Cubic](../enums/KeyInterpolationMode.md) interpolation. These types will revert
to [Constant](../enums/KeyInterpolationMode.md) interpolation if necessary.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### ValueCurve.Length

Number of keys in the value curve.


Number of keys in the value curve.


**Type:** int

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Basic"]

### ValueCurve.ValueType

Read-only value indicating the type held in this curve.


Read-only value indicating the type held in this curve, or the string
`"Nil"` if there are no keys.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Basic"]

## Methods

### ValueCurve:GetKeyAtIndex

Returns a copy of a key at a given index.


Returns a copy of a key at a given index.


**Parameters**

- index (`int`): The index in the existing set of keys held by this [ValueCurve](ValueCurve.md).


**Returns**

- result (`ValueCurveKey`): A copy of the [ValueCurveKey](../datatypes/ValueCurveKey.md) stored at the given `index`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### ValueCurve:GetKeyIndicesAtTime

Returns the index of the last and first key of a period of time.


The first item in the returned array is the index of the last key with
time less than or equal to `time` (or the lesser of either `1` or the
curve length if no key was found). The second item in the returned array
is the index of the first key with time greater than or equal to `time`
(or the curve length if no key was found satisfying the inequality).


**Parameters**

- time (`float`): A time during the animation. Inputs will be clamped between `0` and
the time of the last key held by this [ValueCurve](ValueCurve.md).


**Returns**

- result (`Array`): An array of two indices bracketing `time`: the index of the last key
at or before `time`, and the index of the first key at or after
`time`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### ValueCurve:GetKeys

Returns a copy of all the keys in the ValueCurve as a Luau array of
[ValueCurveKeys](../datatypes/ValueCurveKey.md).


Returns a copy of all the keys in the [ValueCurve](ValueCurve.md) as a Luau array
of [ValueCurveKeys](../datatypes/ValueCurveKey.md).


**Returns**

- result (`Array`): Array of [ValueCurveKeys](../datatypes/ValueCurveKey.md).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### ValueCurve:GetValueAtTime

Samples the value curve at a given time passed as argument.


Samples the value curve at a given time passed as argument.


**Parameters**

- time (`float`): Time at which to sample the curve.


**Returns**

- result (`Variant?`): Value of the curve at the requested `time`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### ValueCurve:InsertKey

Adds the key passed as an argument to this curve. If a key at the same
time is found, it will be replaced.


Adds the key passed as an argument to this curve. If a key at the same
time is found, it will be replaced. In the returned array, the first value
is `true` if a key was added or `false` if a previous key was replaced;
the second value is the index at which the marker was added.

If there are not yet any keys, then the key may be added. If keys exist,
the type of the value must match those of existing keys; otherwise a
message is printed and `{false, -1}` is returned.


**Parameters**

- key (`ValueCurveKey`): [ValueCurveKey](../datatypes/ValueCurveKey.md) to insert.


**Returns**

- result (`Array`): (see description)


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### ValueCurve:InsertKeyValue

Creates a key for the given value and inserts it at the given time. If a
key at the same time is found, it will be replaced.


Creates a [ValueCurveKey](../datatypes/ValueCurveKey.md) from the given arguments and inserts it
in this curve. If a key at the same time is found, it will be replaced. In
the returned array, the first value is `true` if a key was added or
`false` if a previous key was replaced; the second value is the index at
which the marker was added.

If there are not yet any keys, then the key may be added. If keys exist,
the type of the value must match those of existing keys; otherwise a
message is printed and `{false, -1}` is returned.


**Parameters**

- time (`float`): Time at which to insert the new [ValueCurveKey](../datatypes/ValueCurveKey.md). - type:
number


- value (`Variant`): Value of the inserted [ValueCurveKey](../datatypes/ValueCurveKey.md). - type: any


- Interpolation (`KeyInterpolationMode`): Interpolation mode of the inserted [ValueCurveKey](../datatypes/ValueCurveKey.md). - type:
KeyInterpolationMode


**Returns**

- result (`Array`): (see description)


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### ValueCurve:RemoveKeyAtIndex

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

### ValueCurve:SetKeys

Resets this curve's keys using the [ValueCurveKey](../datatypes/ValueCurveKey.md) array passed
as an argument.


Resets this curve's keys using the [ValueCurveKey](../datatypes/ValueCurveKey.md) array passed
as an argument. Keys in the `keys` array are sorted in ascending time
order before insertion, and keys at duplicated times are removed in a
stable manner.

Returns the number of keys actually inserted. Keys previously stored in
this curve are removed before the keys passed as arguments are added.

The keys must all contain values of the same type. And that type must
match any existing keys. Otherwise a message is printed, the keys are not
added, and `0` is returned.


**Parameters**

- keys (`Array`): Array of [ValueCurveKeys](../datatypes/ValueCurveKey.md).


**Returns**

- result (`int`): Number of keys inserted.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#valuecurve) — 7 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
