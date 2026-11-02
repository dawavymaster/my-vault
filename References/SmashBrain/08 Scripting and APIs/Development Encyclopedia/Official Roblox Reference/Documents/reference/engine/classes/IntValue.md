---
title: IntValue — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/IntValue.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IntValue.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# IntValue

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IntValue.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container object for a single integer.


Stores a single signed [64-bit integer](../../../luau/numbers.md#int64). The
highest allowed value is 2^63-1 or around 9.2 quintillion (9.2^18). Attempting
to store larger numbers causes an
[integer overflow](https://en.wikipedia.org/wiki/Integer_overflow). The lowest
allowed value is -2^63. Practically, however, working with integers larger
than 2^53 (9^15) causes loss of precision since Luau uses double-precision
floating-point to store numbers.

It's possible to store values between 2^53 and 2^63-1 using the
[Properties](../../../studio/properties.md) window since it uses strings to
pass data to the engine, but manipulating large values via Luau scripts
results in loss of precision and rounding as mentioned above.

The main advantage of using **IntValue** lies in its rounding of values to the
nearest integer, with halfway cases rounded away from 0. For values outside of
this range, use [NumberValue](NumberValue.md) instead.

Like all [ValueBase](ValueBase.md) objects, this single value is stored in the
[Value](IntValue.md) property. The `Changed` event fires with the new
value being stored in the object, instead of a string representing the
property being changed.


**Inherits:** [ValueBase](ValueBase.md)

**Memory Category:** Instances

## Properties

### IntValue.Value

Used to hold an integer.


Used to hold an integer.


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Simulationaccess:** true

## Events

### IntValue.Changed

Fires whenever the [IntValue.Value](IntValue.md) is changed.


Fires whenever the [IntValue.Value](IntValue.md) changes. It runs with the new
value being stored in the argument object, instead of a string
representing the property being changed.

Listening for the `Changed` signal can be useful in games that use
`IntValues` to track values like leaderboard statistics or item prices.


**Code Samples:** ["IntValue-Changed1"]

**Parameters**

- value (`int64`): The new value after the change.


**Security:** None

### IntValue.changed

**Parameters**

- value (`int64`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This deprecated event is a variant of `Class.IntValue.Changed` which
should be used instead.


**Security:** None

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#intvalue) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
