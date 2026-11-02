---
title: "Godot 4.7 - Parallax2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_parallax2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_parallax2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_parallax2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Parallax2D


**Inherits:** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A node used to create a parallax scrolling background.



## Description


A **Parallax2D** is used to create a parallax effect. It can move at a different speed relative to the camera movement using `scroll_scale`. This creates an illusion of depth in a 2D game. If manual scrolling is desired, the [Camera2D](class_camera2d.md) position can be ignored with `ignore_camera_scroll`.

**Note:** Any changes to this node's position made after it enters the scene tree will be overridden if `ignore_camera_scroll` is `false` or `screen_offset` is modified.



## Tutorials


- [2D Parallax](../tutorials/2d/2d_parallax.md)



## Properties




```text
+---------------------------------------------------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                                       | :ref:`autoscroll<class_Parallax2D_property_autoscroll>`                     | ``Vector2(0, 0)``                                                             |
+---------------------------------------------------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                             | :ref:`follow_viewport<class_Parallax2D_property_follow_viewport>`           | ``true``                                                                      |
+---------------------------------------------------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                             | :ref:`ignore_camera_scroll<class_Parallax2D_property_ignore_camera_scroll>` | ``false``                                                                     |
+---------------------------------------------------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                                       | :ref:`limit_begin<class_Parallax2D_property_limit_begin>`                   | ``Vector2(-10000000, -10000000)``                                             |
+---------------------------------------------------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                                       | :ref:`limit_end<class_Parallax2D_property_limit_end>`                       | ``Vector2(10000000, 10000000)``                                               |
+---------------------------------------------------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`PhysicsInterpolationMode<enum_Node_PhysicsInterpolationMode>` | physics_interpolation_mode                                                  | ``2`` (overrides :ref:`Node<class_Node_property_physics_interpolation_mode>`) |
+---------------------------------------------------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                                       | :ref:`repeat_size<class_Parallax2D_property_repeat_size>`                   | ``Vector2(0, 0)``                                                             |
+---------------------------------------------------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                               | :ref:`repeat_times<class_Parallax2D_property_repeat_times>`                 | ``1``                                                                         |
+---------------------------------------------------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                                       | :ref:`screen_offset<class_Parallax2D_property_screen_offset>`               | ``Vector2(0, 0)``                                                             |
+---------------------------------------------------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                                       | :ref:`scroll_offset<class_Parallax2D_property_scroll_offset>`               | ``Vector2(0, 0)``                                                             |
+---------------------------------------------------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                                       | :ref:`scroll_scale<class_Parallax2D_property_scroll_scale>`                 | ``Vector2(1, 1)``                                                             |
+---------------------------------------------------------------------+-----------------------------------------------------------------------------+-------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_autoscroll**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_autoscroll**\ (\ )

Velocity at which the offset scrolls automatically, in pixels per second.


----





- |void| **set_follow_viewport**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_follow_viewport**\ (\ )

If `true`, this **Parallax2D** is offset by the current camera's position. If the **Parallax2D** is in a [CanvasLayer](class_canvaslayer.md) separate from the current camera, it may be desired to match the value with [CanvasLayer.follow_viewport_enabled](class_canvaslayer.md).


----





- |void| **set_ignore_camera_scroll**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_ignore_camera_scroll**\ (\ )

If `true`, **Parallax2D**'s position is not affected by the position of the camera.


----





- |void| **set_limit_begin**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_limit_begin**\ (\ )

Top-left limits for scrolling to begin. If the camera is outside of this limit, the **Parallax2D** stops scrolling. Must be lower than `limit_end` minus the viewport size to work.


----





- |void| **set_limit_end**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_limit_end**\ (\ )

Bottom-right limits for scrolling to end. If the camera is outside of this limit, the **Parallax2D** will stop scrolling. Must be higher than `limit_begin` and the viewport size combined to work.


----





- |void| **set_repeat_size**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_repeat_size**\ (\ )

Repeats the [Texture2D](class_texture2d.md) of each of this node's children and offsets them by this value. When scrolling, the node's position loops, giving the illusion of an infinite scrolling background if the values are larger than the screen size. If an axis is set to `0`, the [Texture2D](class_texture2d.md) will not be repeated.


----





- |void| **set_repeat_times**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_repeat_times**\ (\ )

Overrides the amount of times the texture repeats. Each texture copy spreads evenly from the original by `repeat_size`. Useful for when zooming out with a camera.


----





- |void| **set_screen_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_screen_offset**\ (\ )

Offset used to scroll this **Parallax2D**. This value is updated automatically unless `ignore_camera_scroll` is `true`.


----





- |void| **set_scroll_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_scroll_offset**\ (\ )

The **Parallax2D**'s offset. Similar to `screen_offset` and [Node2D.position](class_node2d.md), but will not be overridden.

**Note:** Values will loop if `repeat_size` is set higher than `0`.


----





- |void| **set_scroll_scale**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_scroll_scale**\ (\ )

Multiplier to the final **Parallax2D**'s offset. Can be used to simulate distance from the camera.

For example, a value of `1` scrolls at the same speed as the camera. A value greater than `1` scrolls faster, making objects appear closer. Less than `1` scrolls slower, making objects appear further, and a value of `0` stops the objects completely.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [Camera2D](class_camera2d.md) · [Vector2](class_vector2.md) · [bool](class_bool.md) · [int](class_int.md) · [CanvasLayer](class_canvaslayer.md) · [Texture2D](class_texture2d.md) · [2D Parallax](../tutorials/2d/2d_parallax.md)
