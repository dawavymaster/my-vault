---
title: "Godot 4.7 - ParallaxBackground"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_parallaxbackground.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_parallaxbackground.rst) · [Unmodified local source](../../Source%20Files/classes/class_parallaxbackground.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ParallaxBackground


**Deprecated:** Use the [Parallax2D](class_parallax2d.md) node instead.

**Inherits:** [CanvasLayer](class_canvaslayer.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A node used to create a parallax scrolling background.



## Description


A ParallaxBackground uses one or more [ParallaxLayer](class_parallaxlayer.md) child nodes to create a parallax effect. Each [ParallaxLayer](class_parallaxlayer.md) can move at a different speed using [ParallaxLayer.motion_offset](class_parallaxlayer.md). This creates an illusion of depth in a 2D game. If not used with a [Camera2D](class_camera2d.md), you must manually calculate the `scroll_offset`.

**Note:** Each **ParallaxBackground** is drawn on one specific [Viewport](class_viewport.md) and cannot be shared between multiple [Viewport](class_viewport.md)\ s, see [CanvasLayer.custom_viewport](class_canvaslayer.md). When using multiple [Viewport](class_viewport.md)\ s, for example in a split-screen game, you need create an individual **ParallaxBackground** for each [Viewport](class_viewport.md) you want it to be drawn on.



## Properties




```text
+-------------------------------+-----------------------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`int<class_int>`         | layer                                                                                         | ``-100`` (overrides :ref:`CanvasLayer<class_CanvasLayer_property_layer>`) |
+-------------------------------+-----------------------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`scroll_base_offset<class_ParallaxBackground_property_scroll_base_offset>`               | ``Vector2(0, 0)``                                                         |
+-------------------------------+-----------------------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`scroll_base_scale<class_ParallaxBackground_property_scroll_base_scale>`                 | ``Vector2(1, 1)``                                                         |
+-------------------------------+-----------------------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`       | :ref:`scroll_ignore_camera_zoom<class_ParallaxBackground_property_scroll_ignore_camera_zoom>` | ``false``                                                                 |
+-------------------------------+-----------------------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`scroll_limit_begin<class_ParallaxBackground_property_scroll_limit_begin>`               | ``Vector2(0, 0)``                                                         |
+-------------------------------+-----------------------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`scroll_limit_end<class_ParallaxBackground_property_scroll_limit_end>`                   | ``Vector2(0, 0)``                                                         |
+-------------------------------+-----------------------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`scroll_offset<class_ParallaxBackground_property_scroll_offset>`                         | ``Vector2(0, 0)``                                                         |
+-------------------------------+-----------------------------------------------------------------------------------------------+---------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_scroll_base_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_scroll_base_offset**\ (\ )

The base position offset for all [ParallaxLayer](class_parallaxlayer.md) children.


----





- |void| **set_scroll_base_scale**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_scroll_base_scale**\ (\ )

The base motion scale for all [ParallaxLayer](class_parallaxlayer.md) children.


----





- |void| **set_ignore_camera_zoom**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_ignore_camera_zoom**\ (\ )

If `true`, elements in [ParallaxLayer](class_parallaxlayer.md) child aren't affected by the zoom level of the camera.


----





- |void| **set_limit_begin**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_limit_begin**\ (\ )

Top-left limits for scrolling to begin. If the camera is outside of this limit, the background will stop scrolling. Must be lower than `scroll_limit_end` to work.


----





- |void| **set_limit_end**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_limit_end**\ (\ )

Bottom-right limits for scrolling to end. If the camera is outside of this limit, the background will stop scrolling. Must be higher than `scroll_limit_begin` to work.


----





- |void| **set_scroll_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_scroll_offset**\ (\ )

The ParallaxBackground's scroll value. Calculated automatically when using a [Camera2D](class_camera2d.md), but can be used to manually manage scrolling when no camera is present.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Parallax2D](class_parallax2d.md) · [CanvasLayer](class_canvaslayer.md) · [Node](class_node.md) · [Object](class_object.md) · [ParallaxLayer](class_parallaxlayer.md) · [Camera2D](class_camera2d.md) · [Viewport](class_viewport.md) · [int](class_int.md) · [Vector2](class_vector2.md) · [bool](class_bool.md)
