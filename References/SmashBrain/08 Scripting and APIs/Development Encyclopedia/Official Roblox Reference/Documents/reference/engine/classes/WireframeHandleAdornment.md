---
title: WireframeHandleAdornment — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/WireframeHandleAdornment.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WireframeHandleAdornment.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# WireframeHandleAdornment

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WireframeHandleAdornment.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Renders a wireframe adornment consisting of one or more lines onto a
[BasePart](BasePart.md) (including [Terrain](https://create.roblox.com/docs/reference/engine/classes/Terrain.md%29) or into the [Workspace](Workspace.md).


`WireframeHandleAdornment` renders a wireframe adornment consisting of one or
more lines onto a [BasePart](BasePart.md) (including [Terrain](https://create.roblox.com/docs/reference/engine/classes/Terrain.md%29) or into the
[Workspace](Workspace.md). If parented to a player's [PlayerGui](PlayerGui.md) or the
[CoreGui](CoreGui.md), this adornment can listen to input events for purposes such
as making dragger tools.

Note that a `WireframeHandleAdornment` instance **begins empty** and you must
add lines or paths to it through methods like
[AddLines()](WireframeHandleAdornment.md) or
[AddPath()](WireframeHandleAdornment.md).

The rendered wireframe can be customized visually through its
[Thickness](WireframeHandleAdornment.md),
[Color3](WireframeHandleAdornment.md), and
[Transparency](WireframeHandleAdornment.md) properties,
although these properties only affect subsequent draws and do not update lines
already drawn into the adornment.


**Inherits:** [HandleAdornment](HandleAdornment.md)

**Memory Category:** Instances

**Code Samples:** ["WireframeHandleAdornment-Basic-Path", "WireframeHandleAdornment-Multicolor"]

## Properties

### WireframeHandleAdornment.Scale

The **XYZ** scale of the wireframe adornment.


This property specifies the **XYZ** scale of the wireframe adornment as a
[Vector3](../datatypes/Vector3.md). For example, a scale of
[Vector3.new(1, 2, 1)](../datatypes/Vector3.md) will scale the adornment twice its normal
size on the **Y** axis while keeping the **X** and **Z** axes unchanged.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### WireframeHandleAdornment.Thickness

Thickness of the wireframe adornment's lines in pixels.


This property determines the thickness of the wireframe adornment's lines
in pixels. Note that this visual thickness does not change relative to the
adornment's distance from the viewer's camera.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

## Methods

### WireframeHandleAdornment:AddLine

Adds a line to the wireframe adornment from a starting point to an ending
point relative to the center of the
[Adornee](WireframeHandleAdornment.md).


This method adds a line to the wireframe adornment from a starting point
to an ending point, both defined as a [Vector3](../datatypes/Vector3.md) relative to the
center of the [Adornee](WireframeHandleAdornment.md).

Note that you can make a multicolor wireframe by changing the adornment's
[Color3](WireframeHandleAdornment.md) property before new lines
are drawn via [AddLine()](WireframeHandleAdornment.md), as
demonstrated in the following code sample.


**Code Samples:** ["WireframeHandleAdornment-Multicolor"]

**Parameters**

- from (`Vector3`): Starting point of the line.


- to (`Vector3`): Ending point of the line.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic", "UI"]

### WireframeHandleAdornment:AddLines

Adds one or more lines to the wireframe adornment using an array.


This method adds one or more lines of the current
[Color3](WireframeHandleAdornment.md) color to the wireframe
adornment using an array. Each pair of [Vector3](../datatypes/Vector3.md) points in the
array acts as a starting point and ending point for a line, relative to
the center of the [Adornee](WireframeHandleAdornment.md).

Note that lines are rendered independently and their ending points are not
connected to the starting point of any other line. To connect multiple
line segments in a sequence from point to point, see
[AddPath()](WireframeHandleAdornment.md).


**Code Samples:** ["WireframeHandleAdornment-Lines-Array"]

**Parameters**

- points (`Array`): Array of [Vector3](../datatypes/Vector3.md) points in which each pair acts as a
starting point and ending point for a line.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic", "UI"]

### WireframeHandleAdornment:AddPath

Adds multiple line segments to the wireframe adornment in a sequence from
point to point.


This method adds multiple line segments of the current
[Color3](WireframeHandleAdornment.md) color to the wireframe
adornment in a sequence from point to point. The path can be closed
(ending point connected to starting point) by setting the `loop` parameter
to `true`.


**Code Samples:** ["WireframeHandleAdornment-Basic-Path"]

**Parameters**

- points (`Array`): Array of [Vector3](../datatypes/Vector3.md) points to connect in sequence with line
segments.


- loop (`boolean`): Whether the path is closed by connecting its ending point to its
starting point with an additional line.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic", "UI"]

### WireframeHandleAdornment:AddText

Adds a text label to the wireframe adornment.


Adds a text label to the wireframe adornment at a [Vector3](../datatypes/Vector3.md) point
relative to the center of the
[Adornee](WireframeHandleAdornment.md). You can adjust the size
of the text through the `size` parameter, and the label renders in the
current [Color3](WireframeHandleAdornment.md) color.


**Parameters**

- point (`Vector3`): Position of the text in the adornment.


- text (`string`): String to display.


- size (`int`): Size of the text.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic", "UI"]

### WireframeHandleAdornment:Clear

Instantly clears all lines and text in the wireframe adornment.


Instantly clears all lines and text in the wireframe adornment.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic", "UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#wireframehandleadornment) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
