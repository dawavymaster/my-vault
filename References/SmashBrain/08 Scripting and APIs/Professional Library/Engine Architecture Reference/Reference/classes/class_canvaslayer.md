---
title: "Godot 4.7 - CanvasLayer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_canvaslayer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_canvaslayer.rst) · [Unmodified local source](../../Source%20Files/classes/class_canvaslayer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CanvasLayer


**Inherits:** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [ParallaxBackground](class_parallaxbackground.md)

A node used for independent rendering of objects within a 2D scene.



## Description



**CanvasLayer**\ s can be hidden and they can also optionally follow the viewport. This makes them useful for HUDs like health bar overlays (on layers `1` and higher) or backgrounds (on layers `-1` and lower).

**Note:** Embedded [Window](class_window.md)\ s are placed on layer `1024`. [CanvasItem](class_canvasitem.md)\ s on layers `1025` and higher appear in front of embedded windows.

**Note:** Each **CanvasLayer** is drawn on one specific [Viewport](class_viewport.md) and cannot be shared between multiple [Viewport](class_viewport.md)\ s, see `custom_viewport`. When using multiple [Viewport](class_viewport.md)\ s, for example in a split-screen game, you need to create an individual **CanvasLayer** for each [Viewport](class_viewport.md) you want it to be drawn on.



## Tutorials


- [Viewport and canvas transforms](../tutorials/2d/2d_transforms.md)

- [Canvas layers](../tutorials/2d/canvas_layers.md)

- [2D Dodge The Creeps Demo](https://godotengine.org/asset-library/asset/2712)



## Properties




```text
+---------------------------------------+------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Node<class_Node>`               | :ref:`custom_viewport<class_CanvasLayer_property_custom_viewport>`                 |                                   |
+---------------------------------------+------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`bool<class_bool>`               | :ref:`follow_viewport_enabled<class_CanvasLayer_property_follow_viewport_enabled>` | ``false``                         |
+---------------------------------------+------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`float<class_float>`             | :ref:`follow_viewport_scale<class_CanvasLayer_property_follow_viewport_scale>`     | ``1.0``                           |
+---------------------------------------+------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`int<class_int>`                 | :ref:`layer<class_CanvasLayer_property_layer>`                                     | ``1``                             |
+---------------------------------------+------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Vector2<class_Vector2>`         | :ref:`offset<class_CanvasLayer_property_offset>`                                   | ``Vector2(0, 0)``                 |
+---------------------------------------+------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`float<class_float>`             | :ref:`rotation<class_CanvasLayer_property_rotation>`                               | ``0.0``                           |
+---------------------------------------+------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Vector2<class_Vector2>`         | :ref:`scale<class_CanvasLayer_property_scale>`                                     | ``Vector2(1, 1)``                 |
+---------------------------------------+------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Transform2D<class_Transform2D>` | :ref:`transform<class_CanvasLayer_property_transform>`                             | ``Transform2D(1, 0, 0, 1, 0, 0)`` |
+---------------------------------------+------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`bool<class_bool>`               | :ref:`visible<class_CanvasLayer_property_visible>`                                 | ``true``                          |
+---------------------------------------+------------------------------------------------------------------------------------+-----------------------------------+
```




## Methods




```text
+---------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`                 | :ref:`get_canvas<class_CanvasLayer_method_get_canvas>`\ (\ ) |const|                   |
+---------------------------------------+----------------------------------------------------------------------------------------+
| :ref:`Transform2D<class_Transform2D>` | :ref:`get_final_transform<class_CanvasLayer_method_get_final_transform>`\ (\ ) |const| |
+---------------------------------------+----------------------------------------------------------------------------------------+
| |void|                                | :ref:`hide<class_CanvasLayer_method_hide>`\ (\ )                                       |
+---------------------------------------+----------------------------------------------------------------------------------------+
| |void|                                | :ref:`show<class_CanvasLayer_method_show>`\ (\ )                                       |
+---------------------------------------+----------------------------------------------------------------------------------------+
```



----



## Signals




**visibility_changed**\ (\ ) `🔗`

Emitted when visibility of the layer is changed. See `visible`.


----



## Property Descriptions






- |void| **set_custom_viewport**\ (\ value\: [Node](class_node.md)\ )
- [Node](class_node.md) **get_custom_viewport**\ (\ )

The custom [Viewport](class_viewport.md) node assigned to the **CanvasLayer**. If `null`, uses the default viewport instead.


----





- |void| **set_follow_viewport**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_following_viewport**\ (\ )

If enabled, the **CanvasLayer** maintains its position in world space. If disabled, the **CanvasLayer** stays in a fixed position on the screen.

Together with `follow_viewport_scale`, this can be used for a pseudo-3D effect.


----





- |void| **set_follow_viewport_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_follow_viewport_scale**\ (\ )

Scales the layer when using `follow_viewport_enabled`. Layers moving into the foreground should have increasing scales, while layers moving into the background should have decreasing scales.


----





- |void| **set_layer**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_layer**\ (\ )

Layer index for draw order. Lower values are drawn behind higher values.

**Note:** If multiple CanvasLayers have the same layer index, [CanvasItem](class_canvasitem.md) children of one CanvasLayer are drawn behind the [CanvasItem](class_canvasitem.md) children of the other CanvasLayer. Which CanvasLayer is drawn in front is non-deterministic.

**Note:** The layer index should be between [RenderingServer.CANVAS_LAYER_MIN](class_renderingserver.md) and [RenderingServer.CANVAS_LAYER_MAX](class_renderingserver.md) (inclusive). Any other value will wrap around.


----





- |void| **set_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_offset**\ (\ )

The layer's base offset.


----





- |void| **set_rotation**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_rotation**\ (\ )

The layer's rotation in radians.


----





- |void| **set_scale**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_scale**\ (\ )

The layer's scale.


----





- |void| **set_transform**\ (\ value\: [Transform2D](class_transform2d.md)\ )
- [Transform2D](class_transform2d.md) **get_transform**\ (\ )

The layer's transform.


----





- |void| **set_visible**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_visible**\ (\ )

If `false`, any [CanvasItem](class_canvasitem.md) under this **CanvasLayer** will be hidden.

Unlike [CanvasItem.visible](class_canvasitem.md), visibility of a **CanvasLayer** isn't propagated to underlying layers.


----



## Method Descriptions





Returns the RID of the canvas used by this layer.


----




Returns the transform from the **CanvasLayer**\ s coordinate system to the [Viewport](class_viewport.md)\ s coordinate system.


----



|void| **hide**\ (\ ) `🔗`

Hides any [CanvasItem](class_canvasitem.md) under this **CanvasLayer**. This is equivalent to setting `visible` to `false`.


----



|void| **show**\ (\ ) `🔗`

Shows any [CanvasItem](class_canvasitem.md) under this **CanvasLayer**. This is equivalent to setting `visible` to `true`.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Node](class_node.md) · [Object](class_object.md) · [ParallaxBackground](class_parallaxbackground.md) · [CanvasItem](class_canvasitem.md) · [Window](class_window.md) · [Viewport](class_viewport.md) · [bool](class_bool.md) · [float](class_float.md) · [int](class_int.md) · [Vector2](class_vector2.md) · [Transform2D](class_transform2d.md) · [RID](class_rid.md) · [RenderingServer](class_renderingserver.md) · [Viewport and canvas transforms](../tutorials/2d/2d_transforms.md) · [Canvas layers](../tutorials/2d/canvas_layers.md)
