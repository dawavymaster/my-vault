---
title: CFrameValue — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/CFrameValue.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CFrameValue.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CFrameValue

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CFrameValue.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container object for a single CFrame value.


A container object for a single [CFrame](../datatypes/CFrame.md) value.


**Inherits:** [ValueBase](ValueBase.md)

**Memory Category:** Instances

**Code Samples:** ["Store-the-Camera-s-CFrame"]

## Properties

### CFrameValue.Value

Used to hold a [CFrame](../datatypes/CFrame.md) value.


Used to hold a [CFrame](../datatypes/CFrame.md) value.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Simulationaccess:** true

## Events

### CFrameValue.Changed

Fired whenever the [CFrameValue.Value](CFrameValue.md) of the CFrameValue is
changed.


Fired whenever the [CFrameValue.Value](CFrameValue.md) of the [CFrameValue](CFrameValue.md) is
changed. It will run with the new value being stored in the argument
object, instead of a string representing the property being changed.

This event, like other changed events, can be used to track when an
CFrameValue changes and to track the different values that it may change
to.

For instance, this even may be useful in games that rely on CFrameValues
to track game object [CFrame](../datatypes/CFrame.md) positions and movements.

Equivalent changed events exist for similar objects, such as
[NumberValue](NumberValue.md) and [StringValue](StringValue.md), depending on what object type
best suits the need.


**Code Samples:** ["CFrameValue-Changed1"]

**Parameters**

- value (`CFrame`): The new value after the change.


**Security:** None

### CFrameValue.changed

**Parameters**

- value (`CFrame`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This event is a deprecated variant of `Class.CFrameValue.Changed` which
should be used instead.


**Security:** None

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#cframevalue) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
