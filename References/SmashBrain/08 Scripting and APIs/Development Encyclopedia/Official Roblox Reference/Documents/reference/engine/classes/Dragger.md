---
title: Dragger — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Dragger.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Dragger.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Dragger

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Dragger.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A helper object used to create tools that can drag parts.


The **Dragger** object is a helper object used to create tools that can drag
parts. It is expected (but not required) to be used with [Mouse](Mouse.md) events.

Primarily used with the RbxStamper library.


**Inherits:** [Instance](Instance.md)

**Deprecation Message:** This class has been deprecated, as it does not work well with
`Class.Workspace.FilteringEnabled|FilteringEnabled`, and should not be used in
new work.


**Memory Category:** Instances

## Methods

### Dragger:AxisRotate

Rotates the currently dragged part(s) by 90 degrees on the given axis.


Rotates the currently dragged part(s) by 90 degrees around the specified
world axis. This method can only be called while a drag is actively in
progress (after [Dragger:MouseDown()](Dragger.md) has been called and
[Dragger:MouseMove()](Dragger.md) has initiated movement). The `axis` parameter
defaults to [Axis.X](../enums/Axis.md).

For single-part drags the rotation is performed about the snap face axis.
For multi-part drags the rotation is applied around the computed center of
the part group using a collision-aware routine that prevents overlap with
surrounding geometry.


**Parameters**

- axis (`Axis`): The [Axis](../enums/Axis.md) (`X`, `Y`, or `Z`) around which to rotate.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

### Dragger:MouseDown

Initializes a dragging action, specifying which parts to use when
dragging.


Initializes a dragging action by registering the parts to drag and the
point on the mouse part where the interaction began. This method does not
immediately begin moving parts; actual movement starts on a subsequent
[Dragger:MouseMove()](Dragger.md) call once the mouse has moved beyond a
break-free threshold (half the current grid snap distance).

`mousePart` must be a [BasePart](BasePart.md) that is both a member of `parts`
and a descendant of [Workspace](Workspace.md). Calling this method while a drag is
already active (before [Dragger:MouseUp()](https://create.roblox.com/docs/reference/engine/classes/Dragger.md%29) throws an error. While a
drag is pending, camera mouse-pan is disabled so that mouse movement
applies to the drag instead of the viewport.


**Parameters**

- mousePart (`Instance`): The [BasePart](BasePart.md) under the mouse that serves as the drag handle.
Must be a member of `parts` and must be in the [Workspace](Workspace.md).


- pointOnMousePart (`Vector3`): A [Vector3](../datatypes/Vector3.md) in the local coordinate space of `mousePart`
indicating where the mouse initially contacted the part.


- parts (`Instances`): An array of [BaseParts](BasePart.md) to move together during the
drag. Must include `mousePart` and contain at least one element.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

### Dragger:MouseMove

Tries to move the currently dragged part to the point where MouseRay hits
another part.


Attempts to move the currently dragged parts to the location indicated by
`mouseRay`. Must be called after [Dragger:MouseDown()](Dragger.md).

On the first call that detects sufficient mouse movement (exceeding half
the grid snap distance), the method transitions into active dragging: it
un-joins the dragged parts from surrounding geometry, aligns them to the
grid, and begins tracking movement. On each subsequent call, the ray is
cast against other parts in the [Workspace](Workspace.md) (or against the world
ground plane at Y = 0 if nothing is hit), and the dragged parts are moved
toward that snap point using a collision-aware algorithm that prevents
them from overlapping existing geometry. Single-part drags use surface
snapping; multi-part drags use grid-aligned displacement with Y-drop
collision avoidance.


**Parameters**

- mouseRay (`Ray`): A [Ray](../datatypes/Ray.md) representing the current mouse position in world
space (origin at the camera, direction toward the pointer).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

### Dragger:MouseUp

Stops the current dragging action (made by [Dragger:MouseDown()](https://create.roblox.com/docs/reference/engine/classes/Dragger.md%29).


Stops the current dragging action initiated by
[Dragger:MouseDown()](Dragger.md). If parts were actively being dragged, this
method re-joins them to adjacent geometry and finalizes their position. If
`MouseDown` was called but the mouse never moved far enough to begin
actual dragging, the state is simply reset. In both cases camera mouse-pan
is re-enabled.

Calling this method without a prior [Dragger:MouseDown()](Dragger.md) throws an
error.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#dragger) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
