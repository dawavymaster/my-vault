---
title: BoolValue — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BoolValue.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BoolValue.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BoolValue

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BoolValue.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container object for a single boolean value.


Stores a single boolean value. The value can be used for many things,
including to communicate between scripts.

Like all [ValueBase](ValueBase.md) objects, this single value is stored in the
[Value](BoolValue.md) property. The `Changed` event fires with the new
value being stored in the object, instead of a string representing the
property being changed.


**Inherits:** [ValueBase](ValueBase.md)

**Memory Category:** Instances

## Properties

### BoolValue.Value

Used to hold a boolean value.


Used to hold a boolean value.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Simulationaccess:** true

## Events

### BoolValue.Changed

Fires whenever the [BoolValue.Value](BoolValue.md) is changed.


Fires whenever the [BoolValue.Value](BoolValue.md) changes. It runs with the new
value being stored in the argument object, instead of a string
representing the property being changed.

Listening for the `Changed` signal can be useful in games that use
`BoolValues` to track switch or enabled states.


**Code Samples:** ["BoolValue-Changed1"]

**Parameters**

- value (`boolean`): The new value after the change.


**Security:** None

### BoolValue.changed

**Parameters**

- value (`boolean`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This event is a deprecated variant of `Class.BoolValue.Changed` which
should be used instead.


**Security:** None

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#boolvalue) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
