---
title: HandleAdornment — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/HandleAdornment.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HandleAdornment.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# HandleAdornment

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HandleAdornment.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An abstract class inherited by 3D handle adornments.


`HandleAdornment` is an abstract class inherited by 3D handle adornments. If
parented to a player's [PlayerGui](PlayerGui.md) or the [CoreGui](CoreGui.md), handles can
listen to input events for purposes such as making dragger tools.


**Inherits:** [PVAdornment](PVAdornment.md)

**Descendants:** [BoxHandleAdornment](BoxHandleAdornment.md), [ConeHandleAdornment](ConeHandleAdornment.md), [CylinderHandleAdornment](CylinderHandleAdornment.md), [ImageHandleAdornment](ImageHandleAdornment.md), [LineHandleAdornment](LineHandleAdornment.md), [PyramidHandleAdornment](PyramidHandleAdornment.md), [SphereHandleAdornment](SphereHandleAdornment.md), [WireframeHandleAdornment](WireframeHandleAdornment.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### HandleAdornment.AdornCullingMode

Determines whether to automatically cull the adornment.


This property determines whether to automatically cull the adornment based
on distance from the camera.


**Type:** AdornCullingMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### HandleAdornment.AlwaysOnTop

Forces this adornment to render on top of all 3D objects in the workspace.


If `true`, forces this adornment to render on top of all 3D objects in the
workspace. As an exception, setting [ZIndex](HandleAdornment.md)
to `-1` will override an [AlwaysOnTop](HandleAdornment.md)
value of `true` and cause the adornment to appear either in front of or
behind other adornments and objects based on their relative position in
the 3D space.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### HandleAdornment.CFrame

The position and rotation of the object relative to its
[PVAdornment.Adornee](PVAdornment.md).


[CFrame](../datatypes/CFrame.md) position and rotation relative to its
[PVAdornment.Adornee](PVAdornment.md), applied after any translations due to
[SizeRelativeOffset](HandleAdornment.md).


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### HandleAdornment.SizeRelativeOffset

The positional offset of the adornment based on the adornee's
[BasePart.Size](BasePart.md).


By default, an adornment draws in the center of its
[Adornee](HandleAdornment.md), but this property shifts the
adornment's relative position based on the adornee's
[BasePart.Size](BasePart.md).

Note that the units of
[SizeRelativeOffset](HandleAdornment.md) are a
**scale** based on the size of the adornee itself, such that a value of
`1` will move the adornment to the corresponding edge of the adornee. For
example, a value of [Vector3.new(0, 1, 0)](../datatypes/Vector3.md) will shift the
adornment to the exact top of its adornee.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### HandleAdornment.ZIndex

Determines the draw order of this [HandleAdornment](HandleAdornment.md) when
[AlwaysOnTop](HandleAdornment.md) is `true`.


Only applies if [AlwaysOnTop](HandleAdornment.md) is `true`
and determines the draw order of this [HandleAdornment](HandleAdornment.md) relative to
other adornments. It does not relate to the
[ZIndex](GuiObject.md) property for [GuiObjects](GuiObject.md).

Valid values are from `-1` to `10` with higher values drawing on top (in
front) of lesser values. This drawing order will be respected even if an
adornment is in front of or behind another adornment in the 3D space.

As an exception, setting [ZIndex](HandleAdornment.md) to `-1` or
[AlwaysOnTop](HandleAdornment.md) to `false` will cause the
adornment to appear either in front of or behind other adornments and
objects based on their relative position in the 3D space.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

## Events

### HandleAdornment.MouseButton1Down

Fires when a player presses down on their left mouse button while hovering
over the adornment.


This event fires when a player presses down their left mouse button while
hovering over the adornment. Only fires if the adornment is parented to a
player's [PlayerGui](PlayerGui.md) or the [CoreGui](CoreGui.md).


**Security:** None

**Capabilities:** ["Basic", "UI"]

### HandleAdornment.MouseButton1Up

Fires when a player releases their left mouse button while hovering over
the adornment.


This event fires when a player releases their left mouse button while
hovering over the adornment. Only fires if the adornment is parented to a
player's [PlayerGui](PlayerGui.md) or the [CoreGui](CoreGui.md).


**Security:** None

**Capabilities:** ["Basic", "UI"]

### HandleAdornment.MouseEnter

Fires when a player moves their mouse over the adornment.


This event fires when a player moves their mouse over the adornment. Only
fires if the adornment is parented to a player's [PlayerGui](PlayerGui.md) or the
[CoreGui](CoreGui.md).


**Security:** None

**Capabilities:** ["Basic", "UI"]

### HandleAdornment.MouseLeave

Fires when a player moves their mouse out of the adornment.


This event fires when a player moves their mouse out of the adornment.
Only fires if the adornment is parented to a player's [PlayerGui](PlayerGui.md) or
the [CoreGui](CoreGui.md).


**Security:** None

**Capabilities:** ["Basic", "UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#handleadornment) — 9 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
