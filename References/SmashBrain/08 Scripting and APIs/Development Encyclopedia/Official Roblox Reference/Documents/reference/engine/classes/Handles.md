---
title: Handles — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Handles.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Handles.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Handles

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Handles.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Places 3D handles around any object that its [Adornee](Handles.md)
is set to.


The `Handles` object places 3D handles around any object that its
[Adornee](Handles.md) is set to; this property must be set to a 3D
object for the handles to appear. The color can be changed and the shape of
the handles can be set to either arrows or spheres.

For handles to be interactive, they must be parented to a player's
[PlayerGui](PlayerGui.md) or the [CoreGui](CoreGui.md).


**Inherits:** [HandlesBase](HandlesBase.md)

**Memory Category:** Instances

## Properties

### Handles.Faces

Sets which sides the GUI handles will appear.


Sets which sides the GUI handles will appear.


**Type:** Faces

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI", "Input"]

### Handles.Style

Sets the GUI style of the handles.


Sets the GUI style of the handles. Currently there are only two types:
[Resize](../enums/HandlesStyle.md) and [Movement](../enums/HandlesStyle.md).


**Type:** HandlesStyle

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI", "Input"]

## Events

### Handles.MouseButton1Down

Fired when the left mouse button goes down on one of the GUI handles.


Fired when the left mouse button goes down on one of the GUI handles.


**Parameters**

- face (`NormalId`): The [NormalId](../enums/NormalId.md) of the face whose handle was pressed.


**Security:** None

**Capabilities:** ["Basic", "UI", "Input"]

### Handles.MouseButton1Up

Fired when the left mouse button is released on one of the GUI handles.


Fired when the left mouse button is released on one of the GUI handles.


**Parameters**

- face (`NormalId`): The [NormalId](../enums/NormalId.md) of the face whose handle was pressed when the
interaction began.


**Security:** None

**Capabilities:** ["Basic", "UI", "Input"]

### Handles.MouseDrag

Fired when the mouse moves while the MouseButton1Down event has fired, but
the left mouse button has not been released yet.


Fired when the mouse moves while the MouseButton1Down event has fired, but
the left mouse button has not been released yet.


**Parameters**

- face (`NormalId`): The [NormalId](../enums/NormalId.md) of the face whose handle is being dragged.


- distance (`float`): The signed distance, in studs, that the mouse has been dragged along
the handle's axis since [Handles.MouseButton1Down](Handles.md) fired.


**Security:** None

**Capabilities:** ["Basic", "UI", "Input"]

### Handles.MouseEnter

Fired when a mouse "enters" the GUI handle.


Fired when a mouse "enters" the GUI handle.


**Parameters**

- face (`NormalId`): The [NormalId](../enums/NormalId.md) of the face whose handle the mouse moved onto.


**Security:** None

**Capabilities:** ["Basic", "UI", "Input"]

### Handles.MouseLeave

Fired when the mouse leaves the GUI handle.


Fired when the mouse leaves the GUI handle.


**Parameters**

- face (`NormalId`): The [NormalId](../enums/NormalId.md) of the face whose handle the mouse moved off of.


**Security:** None

**Capabilities:** ["Basic", "UI", "Input"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#handles) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
