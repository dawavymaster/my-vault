---
title: ArcHandles — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ArcHandles.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ArcHandles.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ArcHandles

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ArcHandles.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The [ArcHandles](ArcHandles.md) object places 3D arc handles around any 3D object that
its [Adornee](PartAdornment.md) is set to.


The **ArcHandles** object places 3D arc handles around any 3D object that its
[Adornee](PartAdornment.md) is set to. For handles to be
interactive, it must be parented to a player's [PlayerGui](PlayerGui.md) or the
[CoreGui](CoreGui.md).

[Upstream media: ArcHandles example](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/ArcHandles/ArcHandles-Example.jpg)


**Inherits:** [HandlesBase](HandlesBase.md)

**Memory Category:** Instances

## Properties

### ArcHandles.Axes

Sets the current Axes ArcHandles will show.


Sets the current Axes ArcHandles will show.


**Type:** Axes

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI", "Input"]

## Events

### ArcHandles.MouseButton1Down

Fired when the left mouse button goes down on one of the GUI handles.


Fired when the left mouse button goes down on one of the GUI handles.


**Parameters**

- axis (`Axis`): The [Axis](../enums/Axis.md) (`X`, `Y`, or `Z`) of the arc handle on which the left
mouse button was pressed.


**Security:** None

**Capabilities:** ["Basic", "UI", "Input"]

### ArcHandles.MouseButton1Up

Fired when the left mouse button is released on one of the GUI handles.


Fired when the left mouse button is released on one of the GUI handles.


**Parameters**

- axis (`Axis`): The [Axis](../enums/Axis.md) (`X`, `Y`, or `Z`) of the arc handle on which the left
mouse button was released.


**Security:** None

**Capabilities:** ["Basic", "UI", "Input"]

### ArcHandles.MouseDrag

Fired when the mouse moves while the MouseButton1Down event has fired, but
the left mouse button has not been released yet.


Fired when the mouse moves while the MouseButton1Down event has fired, but
the left mouse button has not been released yet.


**Parameters**

- axis (`Axis`): The [Axis](../enums/Axis.md) (`X`, `Y`, or `Z`) of the arc handle being dragged.


- relativeAngle (`float`): The angle, in radians, that the handle has rotated around its axis
relative to the start of the drag.


- deltaRadius (`float`): The change in radius (the cursor's distance from the handle's center)
relative to the start of the drag.


**Security:** None

**Capabilities:** ["Basic", "UI", "Input"]

### ArcHandles.MouseEnter

Fired when a mouse "enters" the GUI handle.


Fired when a mouse "enters" the GUI handle.


**Parameters**

- axis (`Axis`): The [Axis](../enums/Axis.md) (`X`, `Y`, or `Z`) of the arc handle the mouse
entered.


**Security:** None

**Capabilities:** ["Basic", "UI", "Input"]

### ArcHandles.MouseLeave

Fired when the mouse leaves the GUI handle.


Fired when the mouse leaves the GUI handle.


**Parameters**

- axis (`Axis`): The [Axis](../enums/Axis.md) (`X`, `Y`, or `Z`) of the arc handle the mouse left.


**Security:** None

**Capabilities:** ["Basic", "UI", "Input"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#archandles) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
