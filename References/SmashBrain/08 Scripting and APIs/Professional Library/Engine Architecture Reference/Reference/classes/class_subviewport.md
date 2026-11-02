---
title: "Godot 4.7 - SubViewport"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_subviewport.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_subviewport.rst) · [Unmodified local source](../../Source%20Files/classes/class_subviewport.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SubViewport


**Inherits:** [Viewport](class_viewport.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

An interface to a game world that doesn't create a window or draw to the screen directly.



## Description


**SubViewport** Isolates a rectangular region of a scene to be displayed independently. This can be used, for example, to display UI in 3D space.

**Note:** **SubViewport** is a [Viewport](class_viewport.md) that isn't a [Window](class_window.md), i.e. it doesn't draw anything by itself. To display anything, **SubViewport** must have a non-zero size and be either put inside a [SubViewportContainer](class_subviewportcontainer.md) or assigned to a [ViewportTexture](class_viewporttexture.md).

**Note:** [InputEvent](class_inputevent.md)\ s are not passed to a standalone **SubViewport** by default. To ensure [InputEvent](class_inputevent.md) propagation, a **SubViewport** can be placed inside of a [SubViewportContainer](class_subviewportcontainer.md).



## Tutorials


- [Using Viewports](../tutorials/rendering/viewports.md)

- [Viewport and canvas transforms](../tutorials/2d/2d_transforms.md)

- [GUI in 3D Viewport Demo](https://godotengine.org/asset-library/asset/2807)

- [3D in 2D Viewport Demo](https://godotengine.org/asset-library/asset/2804)

- [2D in 3D Viewport Demo](https://godotengine.org/asset-library/asset/2803)

- [Screen Capture Demo](https://godotengine.org/asset-library/asset/2808)

- [Dynamic Split Screen Demo](https://godotengine.org/asset-library/asset/2806)

- [3D Resolution Scaling Demo](https://godotengine.org/asset-library/asset/2805)



## Properties




```text
+------------------------------------------------+----------------------------------------------------------------------------------------+------------------------+
| :ref:`ClearMode<enum_SubViewport_ClearMode>`   | :ref:`render_target_clear_mode<class_SubViewport_property_render_target_clear_mode>`   | ``0``                  |
+------------------------------------------------+----------------------------------------------------------------------------------------+------------------------+
| :ref:`UpdateMode<enum_SubViewport_UpdateMode>` | :ref:`render_target_update_mode<class_SubViewport_property_render_target_update_mode>` | ``2``                  |
+------------------------------------------------+----------------------------------------------------------------------------------------+------------------------+
| :ref:`Vector2i<class_Vector2i>`                | :ref:`size<class_SubViewport_property_size>`                                           | ``Vector2i(512, 512)`` |
+------------------------------------------------+----------------------------------------------------------------------------------------+------------------------+
| :ref:`Vector2i<class_Vector2i>`                | :ref:`size_2d_override<class_SubViewport_property_size_2d_override>`                   | ``Vector2i(0, 0)``     |
+------------------------------------------------+----------------------------------------------------------------------------------------+------------------------+
| :ref:`bool<class_bool>`                        | :ref:`size_2d_override_stretch<class_SubViewport_property_size_2d_override_stretch>`   | ``false``              |
+------------------------------------------------+----------------------------------------------------------------------------------------+------------------------+
| :ref:`int<class_int>`                          | :ref:`view_count<class_SubViewport_property_view_count>`                               | ``1``                  |
+------------------------------------------------+----------------------------------------------------------------------------------------+------------------------+
```



----



## Enumerations




enum **ClearMode**: `🔗`




Always clear the render target before drawing.




Never clear the render target.




Clear the render target on the next frame, then switch to `CLEAR_MODE_NEVER`.


----



enum **UpdateMode**: `🔗`




Do not update the render target.




Update the render target once, then switch to `UPDATE_DISABLED`.




Update the render target only when it is visible. This is the default value.




Update the render target only when its parent is visible.




Always update the render target.


----



## Property Descriptions






- |void| **set_clear_mode**\ (\ value\: `ClearMode`\ )
- `ClearMode` **get_clear_mode**\ (\ )

The clear mode when the sub-viewport is used as a render target.

**Note:** This property is intended for 2D usage.


----





- |void| **set_update_mode**\ (\ value\: `UpdateMode`\ )
- `UpdateMode` **get_update_mode**\ (\ )

The update mode when the sub-viewport is used as a render target.


----





- |void| **set_size**\ (\ value\: [Vector2i](class_vector2i.md)\ )
- [Vector2i](class_vector2i.md) **get_size**\ (\ )

The width and height of the sub-viewport. Must be set to a value greater than or equal to 2 pixels on both dimensions. Otherwise, nothing will be displayed.

**Note:** If the parent node is a [SubViewportContainer](class_subviewportcontainer.md) and its [SubViewportContainer.stretch](class_subviewportcontainer.md) is `true`, the viewport size cannot be changed manually.


----





- |void| **set_size_2d_override**\ (\ value\: [Vector2i](class_vector2i.md)\ )
- [Vector2i](class_vector2i.md) **get_size_2d_override**\ (\ )

The 2D size override of the sub-viewport. If either the width or height is `0`, the override is disabled.


----





- |void| **set_size_2d_override_stretch**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_size_2d_override_stretch_enabled**\ (\ )

If `true`, the 2D size override affects stretch as well.


----





- |void| **set_view_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_view_count**\ (\ )

The number of view layers we are rendering to. Set this to `2` to enable stereo rendering.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Viewport](class_viewport.md) · [Node](class_node.md) · [Object](class_object.md) · [Window](class_window.md) · [SubViewportContainer](class_subviewportcontainer.md) · [ViewportTexture](class_viewporttexture.md) · [InputEvent](class_inputevent.md) · [Vector2i](class_vector2i.md) · [bool](class_bool.md) · [int](class_int.md) · [Using Viewports](../tutorials/rendering/viewports.md) · [Viewport and canvas transforms](../tutorials/2d/2d_transforms.md)
