---
title: "Godot 4.7 - Viewport and canvas transforms"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "2d"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/2d/2d_transforms.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/2d/2d_transforms.rst) · [Unmodified local source](../../../Source%20Files/tutorials/2d/2d_transforms.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Viewport and canvas transforms



## Introduction


This is an overview of the 2D transforms going on for nodes from the
moment they draw their content locally to the time they are drawn onto
the screen. This overview discusses very low-level details of the engine.

The goal of this tutorial is to teach a way for feeding input events to the
Input with a position in the correct coordinate system.

A more extensive description of all coordinate systems and 2d transforms is
available in [doc_2d_coordinate_systems](../../engine_details/architecture/2d_coordinate_systems.md).


## Canvas transform


As mentioned in the previous tutorial, [doc_canvas_layers](canvas_layers.md), every
CanvasItem node (remember that Node2D and Control based nodes use
CanvasItem as their common root) will reside in a *Canvas Layer*. Every
canvas layer has a transform (translation, rotation, scale, etc.) that
can be accessed as a [Transform2D](../../classes/class_transform2d.md).

Also covered in the previous tutorial, nodes are drawn by default in Layer 0,
in the built-in canvas. To put nodes in a different layer, a [CanvasLayer](../../classes/class_canvaslayer.md) node can be used.


## Global canvas transform


Viewports also have a Global Canvas transform (also a
affects all individual *Canvas Layer* transforms. Generally, this is primarily
used in Godot's CanvasItem Editor.


## Stretch transform


Finally, viewports have a *Stretch Transform*, which is used when
resizing or stretching the screen. This transform is used internally (as
described in [doc_multiple_resolutions](../rendering/multiple_resolutions.md)), but can also be manually set
on each viewport.

Input events are multiplied by this transform, but lack the ones above. To
convert InputEvent coordinates to local CanvasItem coordinates, the
function was added for convenience.


## Window transform


The root viewport is a [Window](../../classes/class_window.md). In order to scale and
position the *Window's* content as described in [doc_multiple_resolutions](../rendering/multiple_resolutions.md),
each [Window](../../classes/class_window.md) contains a *window transform*. It is for
example responsible for the black bars at the *Window's* sides so that the
*Viewport* is displayed with a fixed aspect ratio.


## Transform order


To convert a CanvasItem local coordinate to an actual screen coordinate,
the following chain of transforms must be applied:


[Source image: viewport_transforms3.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/2d/img/viewport_transforms3.webp)



## Transform functions


The above graphic shows some available transform functions. All transforms are directed from right
to left, this means multiplying a transform with a coordinate results in a coordinate system
further to the left, multiplying the [affine inverse](../../classes/class_transform2d.md)
of a transform results in a coordinate system further to the right:


```gdscript
# Called from a CanvasItem.
canvas_pos = get_global_transform() * local_pos
local_pos = get_global_transform().affine_inverse() * canvas_pos
```


```csharp
// Called from a CanvasItem.
canvasPos = GetGlobalTransform() * localPos;
localPos = GetGlobalTransform().AffineInverse() * canvasPos;
```

Finally, then, to convert a CanvasItem local coordinates to screen coordinates, just multiply in
the following order:


```gdscript
var screen_coord = get_viewport().get_screen_transform() * get_global_transform_with_canvas() * local_pos
```


```csharp
var screenCoord = GetViewport().GetScreenTransform() * GetGlobalTransformWithCanvas() * localPos;
```

Keep in mind, however, that it is generally not desired to work with screen coordinates. The
recommended approach is to simply work in Canvas coordinates
(`CanvasItem.get_global_transform()`), to allow automatic screen resolution resizing to work
properly.


## Feeding custom input events


It is often desired to feed custom input events to the game. With the above knowledge, to correctly
do this in the focused window, it must be done the following way:


```gdscript
var local_pos = Vector2(10, 20) # Local to Control/Node2D.
var ie = InputEventMouseButton.new()
ie.button_index = MOUSE_BUTTON_LEFT
ie.position = get_viewport().get_screen_transform() * get_global_transform_with_canvas() * local_pos
Input.parse_input_event(ie)
```


```csharp
var localPos = new Vector2(10,20); // Local to Control/Node2D.
var ie = new InputEventMouseButton()
{
    ButtonIndex = MouseButton.Left,
    Position = GetViewport().GetScreenTransform() * GetGlobalTransformWithCanvas() * localPos,
};
Input.ParseInputEvent(ie);
```

Related: [2D hub](../../../Topic%20Hubs/2D.md) · [Library index](../../../INDEX.md) · [2D coordinate systems and 2D transforms](../../engine_details/architecture/2d_coordinate_systems.md) · [Canvas layers](canvas_layers.md) · [Transform2D](../../classes/class_transform2d.md) · [CanvasLayer](../../classes/class_canvaslayer.md) · [Multiple resolutions](../rendering/multiple_resolutions.md) · [CanvasItem](../../classes/class_canvasitem.md) · [Window](../../classes/class_window.md)
