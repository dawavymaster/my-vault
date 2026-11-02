---
title: ObjectValue — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ObjectValue.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ObjectValue.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ObjectValue

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ObjectValue.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container object for a reference to another instance.


Stores a single reference to another object. If this object is duplicated
within Studio and the value refers to an object also being copied, then the
new `ObjectValue` points to the copied object instead of the original.
Otherwise, the same value is kept. Copying and pasting this object clears the
value field.

Like all [ValueBase](ValueBase.md) objects, this single value is stored in the
[Value](ObjectValue.md) property. The `Changed` event fires with the
new value being stored in the object, instead of a string representing the
property being changed.

If [streaming](../../../workspace/streaming/index.md) is enabled, the `Value`
property is nil until the referenced object streams in, at which point the
`Changed` event fires.


**Inherits:** [ValueBase](ValueBase.md)

**Memory Category:** Instances

**Code Samples:** ["ObjectValue-Example"]

## Properties

### ObjectValue.Value

Holds a reference to an instance.


Holds a reference to an instance.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Simulationaccess:** true

## Events

### ObjectValue.Changed

Fires whenever the [ObjectValue.Value](ObjectValue.md) is changed.


Fires whenever the [ObjectValue.Value](ObjectValue.md) changes. It runs with the new
value being stored in the argument object, instead of a string
representing the property being changed.

Listening for the `Changed` signal can be useful in games that use
`ObjectValues` to track game state, such as an RPG targeting system.


**Code Samples:** ["ObjectValue-Changed1"]

**Parameters**

- value (`Instance`): The new value after the change.


**Security:** None

### ObjectValue.changed

**Parameters**

- value (`Instance`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This event is a deprecated variant of `Class.ObjectValue.Changed` which
should be used instead.


**Security:** None

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#objectvalue) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
