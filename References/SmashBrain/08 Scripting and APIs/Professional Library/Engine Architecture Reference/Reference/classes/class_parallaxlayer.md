---
title: "Godot 4.7 - ParallaxLayer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_parallaxlayer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_parallaxlayer.rst) · [Unmodified local source](../../Source%20Files/classes/class_parallaxlayer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ParallaxLayer


**Deprecated:** Use the [Parallax2D](class_parallax2d.md) node instead.

**Inherits:** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A parallax scrolling layer to be used with [ParallaxBackground](class_parallaxbackground.md).



## Description


A ParallaxLayer must be the child of a [ParallaxBackground](class_parallaxbackground.md) node. Each ParallaxLayer can be set to move at different speeds relative to the camera movement or the [ParallaxBackground.scroll_offset](class_parallaxbackground.md) value.

This node's children will be affected by its scroll offset.

**Note:** Any changes to this node's position and scale made after it enters the scene will be ignored.



## Properties




```text
+---------------------------------------------------------------------+------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                                       | :ref:`motion_mirroring<class_ParallaxLayer_property_motion_mirroring>` | ``Vector2(0, 0)``                                                             |
+---------------------------------------------------------------------+------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                                       | :ref:`motion_offset<class_ParallaxLayer_property_motion_offset>`       | ``Vector2(0, 0)``                                                             |
+---------------------------------------------------------------------+------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                                       | :ref:`motion_scale<class_ParallaxLayer_property_motion_scale>`         | ``Vector2(1, 1)``                                                             |
+---------------------------------------------------------------------+------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`PhysicsInterpolationMode<enum_Node_PhysicsInterpolationMode>` | physics_interpolation_mode                                             | ``2`` (overrides :ref:`Node<class_Node_property_physics_interpolation_mode>`) |
+---------------------------------------------------------------------+------------------------------------------------------------------------+-------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_mirroring**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_mirroring**\ (\ )

The interval, in pixels, at which the **ParallaxLayer** is drawn repeatedly. Useful for creating an infinitely scrolling background. If an axis is set to `0`, the **ParallaxLayer** will be drawn only once along that direction.

**Note:** If you want the repetition to pixel-perfect match a [Texture2D](class_texture2d.md) displayed by a child node, you should account for any scale applied to the texture when defining this interval. For example, if you use a child [Sprite2D](class_sprite2d.md) scaled to `0.5` to display a 600x600 texture, and want this sprite to be repeated continuously horizontally, you should set the mirroring to `Vector2(300, 0)`.

**Note:** If the length of the viewport axis is bigger than twice the repeated axis size, it will not repeat infinitely, as the parallax layer only draws 2 instances of the layer at any given time. The visibility window is calculated from the parent [ParallaxBackground](class_parallaxbackground.md)'s position, not the layer's own position. So, if you use mirroring, **do not** change the **ParallaxLayer** position relative to its parent. Instead, if you need to adjust the background's position, set the [CanvasLayer.offset](class_canvaslayer.md) property in the parent [ParallaxBackground](class_parallaxbackground.md).

**Note:** Despite the name, the layer will not be mirrored, it will only be repeated.


----





- |void| **set_motion_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_motion_offset**\ (\ )

The ParallaxLayer's offset relative to the parent ParallaxBackground's [ParallaxBackground.scroll_offset](class_parallaxbackground.md).


----





- |void| **set_motion_scale**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_motion_scale**\ (\ )

Multiplies the ParallaxLayer's motion. If an axis is set to `0`, it will not scroll.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Parallax2D](class_parallax2d.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [ParallaxBackground](class_parallaxbackground.md) · [Vector2](class_vector2.md) · [Texture2D](class_texture2d.md) · [Sprite2D](class_sprite2d.md) · [CanvasLayer](class_canvaslayer.md)
