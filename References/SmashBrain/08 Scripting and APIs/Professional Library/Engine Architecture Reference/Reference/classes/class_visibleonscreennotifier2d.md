---
title: "Godot 4.7 - VisibleOnScreenNotifier2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visibleonscreennotifier2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visibleonscreennotifier2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_visibleonscreennotifier2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisibleOnScreenNotifier2D


**Inherits:** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [VisibleOnScreenEnabler2D](class_visibleonscreenenabler2d.md)

A rectangular region of 2D space that detects whether it is visible on screen.



## Description


**VisibleOnScreenNotifier2D** represents a rectangular region of 2D space. When any part of this region becomes visible on screen or in a viewport, it will emit a `screen_entered` signal, and likewise it will emit a `screen_exited` signal when no part of it remains visible.

If you want a node to be enabled automatically when this region is visible on screen, use [VisibleOnScreenEnabler2D](class_visibleonscreenenabler2d.md).

**Note:** **VisibleOnScreenNotifier2D** uses the render culling code to determine whether it's visible on screen, so it won't function unless [CanvasItem.visible](class_canvasitem.md) is set to `true`.



## Tutorials


- [2D Dodge The Creeps Demo](https://godotengine.org/asset-library/asset/2712)



## Properties




```text
+---------------------------+----------------------------------------------------------------------+-----------------------------+
| :ref:`Rect2<class_Rect2>` | :ref:`rect<class_VisibleOnScreenNotifier2D_property_rect>`           | ``Rect2(-10, -10, 20, 20)`` |
+---------------------------+----------------------------------------------------------------------+-----------------------------+
| :ref:`bool<class_bool>`   | :ref:`show_rect<class_VisibleOnScreenNotifier2D_property_show_rect>` | ``true``                    |
+---------------------------+----------------------------------------------------------------------+-----------------------------+
```




## Methods




```text
+-------------------------+----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`is_on_screen<class_VisibleOnScreenNotifier2D_method_is_on_screen>`\ (\ ) |const| |
+-------------------------+----------------------------------------------------------------------------------------+
```



----



## Signals




**screen_entered**\ (\ ) `🔗`

Emitted when the VisibleOnScreenNotifier2D enters the screen.


----



**screen_exited**\ (\ ) `🔗`

Emitted when the VisibleOnScreenNotifier2D exits the screen.


----



## Property Descriptions






- |void| **set_rect**\ (\ value\: [Rect2](class_rect2.md)\ )
- [Rect2](class_rect2.md) **get_rect**\ (\ )

The VisibleOnScreenNotifier2D's bounding rectangle.


----





- |void| **set_show_rect**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_showing_rect**\ (\ )

If `true`, shows the rectangle area of `rect` in the editor with a translucent magenta fill. Unlike changing the visibility of the VisibleOnScreenNotifier2D, this does not affect the screen culling detection.


----



## Method Descriptions





If `true`, the bounding rectangle is on the screen.

**Note:** It takes one frame for the **VisibleOnScreenNotifier2D**'s visibility to be determined once added to the scene tree, so this method will always return `false` right after it is instantiated, before the draw pass.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [VisibleOnScreenEnabler2D](class_visibleonscreenenabler2d.md) · [Rect2](class_rect2.md) · [bool](class_bool.md)
