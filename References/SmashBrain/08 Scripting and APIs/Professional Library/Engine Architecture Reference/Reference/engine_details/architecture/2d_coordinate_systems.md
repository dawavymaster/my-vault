---
title: "Godot 4.7 - 2D coordinate systems and 2D transforms"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "architecture"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "engine_details/architecture/2d_coordinate_systems.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/architecture/2d_coordinate_systems.rst) · [Unmodified local source](../../../Source%20Files/engine_details/architecture/2d_coordinate_systems.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# 2D coordinate systems and 2D transforms



## Introduction


This is a detailed overview of the available 2D coordinate systems and 2D transforms that are
built in. The basic concepts are covered in [doc_viewport_and_canvas_transforms](../../tutorials/2d/2d_transforms.md).

system to another. In order to use them, it is beneficial to know which coordinate systems are
available in Godot. For a deeper understanding, the [doc_matrices_and_transforms](../../tutorials/math/matrices_and_transforms.md) tutorial
offers insights to the underlying functionality.


## Godot 2D coordinate systems


The following graphic gives an overview of Godot 2D coordinate systems and the available
node-transforms, transform-functions and coordinate-system related functions. At the left
is the OS Window Manager screen, at the right are the [CanvasItems](../../classes/class_canvasitem.md). For
simplicity reasons this graphic doesn't include [SubViewport](../../classes/class_subviewport.md),
and [ParallaxBackground](../../classes/class_parallaxbackground.md) all of which also influence transforms.

The graphic is based on a node tree of the following form: `Root Window (embed Windows)` ⇒
`Window (don't embed Windows)` ⇒ `CanvasLayer` ⇒ `CanvasItem` ⇒ `CanvasItem` ⇒
`CanvasItem`. There are more complex combinations possible, like deeply nested Window and
SubViewports, however this example intends to provide an overview of the methodology in general.


[Source image: transforms_overview.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/engine_details/architecture/img/transforms_overview.webp)


Click graphic to enlarge.

- **Item Coordinates**
    This is the local coordinate system of a [CanvasItem](../../classes/class_canvasitem.md).

- **Parent Item Coordinates**
    This is the local coordinate system of the parent's *CanvasItem*. When positioning
    *CanvasItems* in the *Canvas*, they usually inherit the transformations of their parent
    *CanvasItems*. An exceptions is

- **Canvas Coordinates**
    As mentioned in the previous tutorial [doc_canvas_layers](../../tutorials/2d/canvas_layers.md), there are two types of canvases
    (*Viewport* canvas and *CanvasLayer* canvas) and both have a canvas coordinate system. These
    are also called world coordinates. A *Viewport* can contain multiple *Canvases* with different
    coordinate systems.

- **Viewport Coordinates**
    This is the coordinate system of the [Viewport](../../classes/class_viewport.md).

- **Camera Coordinates**
    This is only used internally for functionality like 3D-camera ray projections.

- **Embedder Coordinates / Screen Coordinates**
    Every *Viewport* (*Window* or *SubViewport*) in the scene tree is embedded either in a
    different node or in the OS Window Manager. This coordinate system's origin is identical to the
    top-left corner of the *Window* or *SubViewport* and its scale is the one of the embedder or
    the OS Window Manager.

    If the embedder is the OS Window Manager, then they are also called Screen Coordinates.

- **Absolute Embedder Coordinates / Absolute Screen Coordinates**
    The origin of this coordinate system is the top-left corner of the embedding node or the OS
    Window Manager screen. Its scale is the one of the embedder or the OS Window Manager.

    If the embedder is the OS Window Manager, then they are also called Absolute Screen
    Coordinates.



## Node transforms


Each of the mentioned nodes have one or more transforms associated with them and the combination of
these nodes infer the transforms between the different coordinate systems. With a few exceptions,
the transforms are [Transform2D](../../classes/class_transform2d.md) and the following list shows details and
effects of each of them.

- **CanvasItem transform**
    *CanvasItems* are either *Control*-nodes or *Node2D*-nodes.

    For *Control* nodes this transform consists of a [position](../../classes/class_control.md)
    relative to the parent's origin and a [scale](../../classes/class_control.md) and

    For *Node2D* nodes [transform](../../classes/class_node2d.md) consists of

    The transform affects the item itself and usually also child-*CanvasItems* and in the case of a
    *SubViewportContainer* it affects the contained *SubViewport*.

- **CanvasLayer transform**
    The *CanvasLayer's* [transform](../../classes/class_canvaslayer.md) affects all
    *CanvasItems* within the *CanvasLayer*. It doesn't affect other *CanvasLayers* or *Windows* in
    its *Viewport*.

- **CanvasLayer follow viewport transform**
    The *follow viewport transform* is an automatically calculated transform, that is based on the
    *Viewport's* [canvas transform](../../classes/class_viewport.md) and the
    *CanvasLayer's* [follow viewport scale](../../classes/class_canvaslayer.md)
    and can be used, if [enabled](../../classes/class_canvaslayer.md), to
    achieve a pseudo-3D effect. It affects the same child nodes as the *CanvasLayer transform*.

- **Viewport canvas transform**
    The [canvas transform](../../classes/class_viewport.md) affects all
    *CanvasItems* in the *Viewport's* default canvas. It also affects *CanvasLayers*, that have
    follow viewport transform enabled. The *Viewport's* active [Camera2D](../../classes/class_camera2d.md)
    works by changing this transform. It doesn't affect this *Viewport's* embedded *Windows*.

- **Viewport global canvas transform**
    *Viewports* also have a [global canvas transform](../../classes/class_viewport.md).
    This is the master transform and affects all individual *Canvas Layer* and embedded *Window*
    transforms. This is primarily used in Godot's CanvasItem Editor.

- **Viewport stretch transform**
    Finally, *Viewports* have a *stretch transform*, which is used when resizing or stretching the
    viewport. This transform is used for [Windows](../../classes/class_window.md) as described in
    non-default [scale](../../classes/class_transform2d.md).

- **Window transform**
    In order to scale and position the *Window's* content as described in
    *window transform*. It is for example responsible for the black bars at the *Window's* sides so
    that the *Viewport* is displayed with a fixed aspect ratio.

- **Window position**
    Every *Window* also has a [position](../../classes/class_window.md) to describe its
    position within its embedder. The embedder can be another *Viewport* or the OS Window Manager.

- **SubViewportContainer shrink transform**
    *SubViewportContainer* if and by what integer factor the contained *SubViewport* should be
    scaled in comparison to the container's size.

Related: [Architecture hub](../../../Topic%20Hubs/Architecture.md) · [Library index](../../../INDEX.md) · [Viewport and canvas transforms](../../tutorials/2d/2d_transforms.md) · [Transform2D](../../classes/class_transform2d.md) · [Matrices and transforms](../../tutorials/math/matrices_and_transforms.md) · [CanvasItem](../../classes/class_canvasitem.md) · [SubViewport](../../classes/class_subviewport.md) · [SubViewportContainer](../../classes/class_subviewportcontainer.md) · [ParallaxLayer](../../classes/class_parallaxlayer.md) · [ParallaxBackground](../../classes/class_parallaxbackground.md) · [Canvas layers](../../tutorials/2d/canvas_layers.md) · [Viewport](../../classes/class_viewport.md) · [Control](../../classes/class_control.md) · [Node2D](../../classes/class_node2d.md) · [CanvasLayer](../../classes/class_canvaslayer.md) · [Camera2D](../../classes/class_camera2d.md) · [Window](../../classes/class_window.md) · [Multiple resolutions](../../tutorials/rendering/multiple_resolutions.md)
