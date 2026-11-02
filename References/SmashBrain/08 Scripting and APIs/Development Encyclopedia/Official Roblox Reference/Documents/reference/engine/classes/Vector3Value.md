---
title: Vector3Value — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Vector3Value.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Vector3Value.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Vector3Value

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Vector3Value.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container object for a single Vector3 value.


A Vector3Value simply holds a Vector3 as a value. This value can be used for
scripts to communicate, for objects to move to a preset location, etc.


**Inherits:** [ValueBase](ValueBase.md)

**Memory Category:** Instances

**Code Samples:** ["Teleporter-Part", "Storing-Vector2-inside-Vector3Value"]

## Properties

### Vector3Value.Value

The stored [Vector3](../datatypes/Vector3.md).


The stored [Vector3](../datatypes/Vector3.md).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Simulationaccess:** true

## Events

### Vector3Value.Changed

Fired whenever [Vector3Value.Value](Vector3Value.md) is changed.


Fired whenever the [Vector3Value.Value](Vector3Value.md) of the [Vector3Value](Vector3Value.md)
is changed. It will run with the new value being stored in the argument
object, instead of a string representing the property being changed.

This event, like other changed events, can be used to track when an
Vector3Value changes and to track the different values that it may change
to.

For instance, this may be useful in games that rely on Vector3Values to
track positions in the game world.

Equivalent changed events exist for similar objects, such as
[NumberValue](NumberValue.md) and [StringValue](StringValue.md), depending on what object type
best suits the need.


**Code Samples:** ["how-to-use-vector3value-changed"]

**Parameters**

- value (`Vector3`): The new value after the change.


**Security:** None

### Vector3Value.changed

**Parameters**

- value (`Vector3`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This deprecated event is a variant of `Class.Vector3Value.Changed` which
should be used instead.


**Security:** None

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#vector3value) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
