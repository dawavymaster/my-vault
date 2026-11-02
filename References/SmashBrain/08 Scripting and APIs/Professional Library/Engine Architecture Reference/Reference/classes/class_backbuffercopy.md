---
title: "Godot 4.7 - BackBufferCopy"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_backbuffercopy.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_backbuffercopy.rst) · [Unmodified local source](../../Source%20Files/classes/class_backbuffercopy.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# BackBufferCopy


**Inherits:** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A node that copies a region of the screen to a buffer for access in shader code.



## Description


Node for back-buffering the currently-displayed screen. The region defined in the **BackBufferCopy** node is buffered with the content of the screen it covers, or the entire screen according to the `copy_mode`. It can be accessed in shader scripts using the screen texture (i.e. a uniform sampler with `hint_screen_texture`).

**Note:** Since this node inherits from [Node2D](class_node2d.md) (and not [Control](class_control.md)), anchors and margins won't apply to child [Control](class_control.md)-derived nodes. This can be problematic when resizing the window. To avoid this, add [Control](class_control.md)-derived nodes as *siblings* to the **BackBufferCopy** node instead of adding them as children.



## Tutorials


- [Screen-reading shaders](../tutorials/shaders/screen-reading_shaders.md)



## Properties




```text
+-----------------------------------------------+-----------------------------------------------------------+---------------------------------+
| :ref:`CopyMode<enum_BackBufferCopy_CopyMode>` | :ref:`copy_mode<class_BackBufferCopy_property_copy_mode>` | ``1``                           |
+-----------------------------------------------+-----------------------------------------------------------+---------------------------------+
| :ref:`Rect2<class_Rect2>`                     | :ref:`rect<class_BackBufferCopy_property_rect>`           | ``Rect2(-100, -100, 200, 200)`` |
+-----------------------------------------------+-----------------------------------------------------------+---------------------------------+
```



----



## Enumerations




enum **CopyMode**: `🔗`




Disables the buffering mode. This means the **BackBufferCopy** node will directly use the portion of screen it covers.




**BackBufferCopy** buffers a rectangular region.




**BackBufferCopy** buffers the entire screen.


----



## Property Descriptions






- |void| **set_copy_mode**\ (\ value\: `CopyMode`\ )
- `CopyMode` **get_copy_mode**\ (\ )

Buffer mode.


----





- |void| **set_rect**\ (\ value\: [Rect2](class_rect2.md)\ )
- [Rect2](class_rect2.md) **get_rect**\ (\ )

The area covered by the **BackBufferCopy**. Only used if `copy_mode` is `COPY_MODE_RECT`.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [Control](class_control.md) · [Rect2](class_rect2.md) · [Screen-reading shaders](../tutorials/shaders/screen-reading_shaders.md)
