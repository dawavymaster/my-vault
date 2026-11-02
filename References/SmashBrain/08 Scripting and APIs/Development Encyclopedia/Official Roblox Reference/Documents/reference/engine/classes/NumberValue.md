---
title: NumberValue — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/NumberValue.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NumberValue.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# NumberValue

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NumberValue.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container object for a single double-precision floating point number.


Store a single [Luau number](https://luau.org/syntax#number-literals), defined
to be
[double-precision floating point number](https://en.wikipedia.org/wiki/Double-precision_floating-point_format),
or more commonly known as a **double**. This stores a number in 64 bits (8
bytes) using the IEEE 754 representation (1 sign bit, 11 exponent bits and 52
fractional bits). Maximum and minimum values are
&PlusMinus;1.7976931348623157e+308, with a range of &PlusMinus;2^53 for exact
integer representations.

Like all [ValueBase](ValueBase.md) objects, this single value is stored in the
[Value](NumberValue.md) property. The `Changed` event fires with the
new value being stored in the object, instead of a string representing the
property being changed.


**Inherits:** [ValueBase](ValueBase.md)

**Memory Category:** Instances

**Code Samples:** ["Changed-Event"]

## Properties

### NumberValue.Value

Used to hold a double value.


Used to hold a double value.


**Type:** double

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Simulationaccess:** true

## Events

### NumberValue.Changed

Fires whenever the [NumberValue.Value](NumberValue.md) is changed.


Fires whenever the [NumberValue.Value](NumberValue.md) changes. It runs with the new
value being stored in the argument object, instead of a string
representing the property being changed.

Listening for the `Changed` signal can be useful in games that use
`NumberValues` to track values like leaderboard statistics or item prices.


**Code Samples:** ["NumberValue-Changed1"]

**Parameters**

- value (`double`): The new value after the change.


**Security:** None

### NumberValue.changed

**Parameters**

- value (`double`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This event is a deprecated variant of `Class.NumberValue.Changed` which
should be used instead.


**Security:** None

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#numbervalue) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
