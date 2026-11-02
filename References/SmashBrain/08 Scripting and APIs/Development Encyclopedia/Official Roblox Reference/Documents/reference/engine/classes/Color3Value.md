---
title: Color3Value — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Color3Value.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Color3Value.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Color3Value

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Color3Value.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container object for a single Color3 value.


A container object for a single [Color3](../datatypes/Color3.md) value.


**Inherits:** [ValueBase](ValueBase.md)

**Memory Category:** Instances

**Code Samples:** ["Set-Color3Value"]

## Properties

### Color3Value.Value

The stored [Color3](../datatypes/Color3.md).


The stored [Color3](../datatypes/Color3.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Simulationaccess:** true

## Events

### Color3Value.Changed

Fired whenever the [Color3Value.Value](Color3Value.md) is changed.


Fired whenever the [Color3Value.Value](Color3Value.md) of the [Color3Value](Color3Value.md) is
changed. It will run with the new value being stored in the argument
object, instead of a string representing the property being changed.

This event, like other changed events, can be used to track when an
Color3Value changes and to track the different values that it may change
to.

For instance, this may be useful in games that rely on Color3Values to
track values such as colors for games using customizable outfits or items.

Equivalent changed events exist for similar objects, such as
[NumberValue](NumberValue.md) and [StringValue](StringValue.md), depending on what object type
best suits the need.


**Code Samples:** ["how-to-use-color3value-changed"]

**Parameters**

- value (`Color3`): The new value after the change.


**Security:** None

### Color3Value.changed

**Parameters**

- value (`Color3`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This deprecated event is a variant of `Class.Color3Value.Changed` which
should be used instead.


**Security:** None

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#color3value) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
