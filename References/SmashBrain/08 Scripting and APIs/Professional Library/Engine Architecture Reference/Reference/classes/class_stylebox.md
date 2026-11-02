---
title: "Godot 4.7 - StyleBox"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_stylebox.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_stylebox.rst) · [Unmodified local source](../../Source%20Files/classes/class_stylebox.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# StyleBox


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [StyleBoxEmpty](https://docs.godotengine.org/en/4.7/classes/class_styleboxempty.html), [StyleBoxFlat](class_styleboxflat.md), [StyleBoxLine](https://docs.godotengine.org/en/4.7/classes/class_styleboxline.html), [StyleBoxTexture](class_styleboxtexture.md)

Abstract base class for defining stylized boxes for UI elements.



## Description


**StyleBox** is an abstract base class for drawing stylized boxes for UI elements. It is used for panels, buttons, [LineEdit](class_lineedit.md) backgrounds, [Tree](class_tree.md) backgrounds, etc. and also for testing a transparency mask for pointer signals. If mask test fails on a **StyleBox** assigned as mask to a control, clicks and motion signals will go through it to the one below.

**Note:** For control nodes that have *Theme Properties*, the `focus` **StyleBox** is displayed over the `normal`, `hover` or `pressed` **StyleBox**. This makes the `focus` **StyleBox** more reusable across different nodes.



## Properties




```text
+---------------------------+-----------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`content_margin_bottom<class_StyleBox_property_content_margin_bottom>` | ``-1.0`` |
+---------------------------+-----------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`content_margin_left<class_StyleBox_property_content_margin_left>`     | ``-1.0`` |
+---------------------------+-----------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`content_margin_right<class_StyleBox_property_content_margin_right>`   | ``-1.0`` |
+---------------------------+-----------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`content_margin_top<class_StyleBox_property_content_margin_top>`       | ``-1.0`` |
+---------------------------+-----------------------------------------------------------------------------+----------+
```




## Methods




```text
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`_draw<class_StyleBox_private_method__draw>`\ (\ to_canvas_item\: :ref:`RID<class_RID>`, rect\: :ref:`Rect2<class_Rect2>`\ ) |virtual| |required| |const| |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Rect2<class_Rect2>`           | :ref:`_get_draw_rect<class_StyleBox_private_method__get_draw_rect>`\ (\ rect\: :ref:`Rect2<class_Rect2>`\ ) |virtual| |const|                                  |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`       | :ref:`_get_minimum_size<class_StyleBox_private_method__get_minimum_size>`\ (\ ) |virtual| |const|                                                              |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`_test_mask<class_StyleBox_private_method__test_mask>`\ (\ point\: :ref:`Vector2<class_Vector2>`, rect\: :ref:`Rect2<class_Rect2>`\ ) |virtual| |const|   |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`draw<class_StyleBox_method_draw>`\ (\ canvas_item\: :ref:`RID<class_RID>`, rect\: :ref:`Rect2<class_Rect2>`\ ) |const|                                   |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`get_content_margin<class_StyleBox_method_get_content_margin>`\ (\ margin\: :ref:`Side<enum_@GlobalScope_Side>`\ ) |const|                                |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`CanvasItem<class_CanvasItem>` | :ref:`get_current_item_drawn<class_StyleBox_method_get_current_item_drawn>`\ (\ ) |const|                                                                      |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`get_margin<class_StyleBox_method_get_margin>`\ (\ margin\: :ref:`Side<enum_@GlobalScope_Side>`\ ) |const|                                                |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`       | :ref:`get_minimum_size<class_StyleBox_method_get_minimum_size>`\ (\ ) |const|                                                                                  |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`       | :ref:`get_offset<class_StyleBox_method_get_offset>`\ (\ ) |const|                                                                                              |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`set_content_margin<class_StyleBox_method_set_content_margin>`\ (\ margin\: :ref:`Side<enum_@GlobalScope_Side>`, offset\: :ref:`float<class_float>`\ )    |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`set_content_margin_all<class_StyleBox_method_set_content_margin_all>`\ (\ offset\: :ref:`float<class_float>`\ )                                          |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`test_mask<class_StyleBox_method_test_mask>`\ (\ point\: :ref:`Vector2<class_Vector2>`, rect\: :ref:`Rect2<class_Rect2>`\ ) |const|                       |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_content_margin**\ (\ margin\: [Side](class_@globalscope.md), offset\: [float](class_float.md)\ )
- [float](class_float.md) **get_content_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

The bottom margin for the contents of this style box. Increasing this value reduces the space available to the contents from the bottom.

If this value is negative, it is ignored and a child-specific margin is used instead. For example, for [StyleBoxFlat](class_styleboxflat.md), the border thickness (if any) is used instead.

It is up to the code using this style box to decide what these contents are: for example, a [Button](class_button.md) respects this content margin for the textual contents of the button.

\ `get_margin()` should be used to fetch this value as consumer instead of reading these properties directly. This is because it correctly respects negative values and the fallback mentioned above.


----





- |void| **set_content_margin**\ (\ margin\: [Side](class_@globalscope.md), offset\: [float](class_float.md)\ )
- [float](class_float.md) **get_content_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

The left margin for the contents of this style box. Increasing this value reduces the space available to the contents from the left.

Refer to `content_margin_bottom` for extra considerations.


----





- |void| **set_content_margin**\ (\ margin\: [Side](class_@globalscope.md), offset\: [float](class_float.md)\ )
- [float](class_float.md) **get_content_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

The right margin for the contents of this style box. Increasing this value reduces the space available to the contents from the right.

Refer to `content_margin_bottom` for extra considerations.


----





- |void| **set_content_margin**\ (\ margin\: [Side](class_@globalscope.md), offset\: [float](class_float.md)\ )
- [float](class_float.md) **get_content_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

The top margin for the contents of this style box. Increasing this value reduces the space available to the contents from the top.

Refer to `content_margin_bottom` for extra considerations.


----



## Method Descriptions




|void| **_draw**\ (\ to_canvas_item\: [RID](class_rid.md), rect\: [Rect2](class_rect2.md)\ ) |virtual| |required| |const| `🔗`


	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----




Virtual method to be implemented by the user. Returns a custom minimum size that the stylebox must respect when drawing. By default `get_minimum_size()` only takes content margins into account. This method can be overridden to add another size restriction. A combination of the default behavior and the output of this method will be used, to account for both sizes.


----





	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----



|void| **draw**\ (\ canvas_item\: [RID](class_rid.md), rect\: [Rect2](class_rect2.md)\ ) |const| `🔗`

Draws this stylebox using a canvas item identified by the given [RID](class_rid.md).

The [RID](class_rid.md) value can either be the result of [CanvasItem.get_canvas_item()](class_canvasitem.md) called on an existing [CanvasItem](class_canvasitem.md)-derived node, or directly from creating a canvas item in the [RenderingServer](class_renderingserver.md) with [RenderingServer.canvas_item_create()](class_renderingserver.md).


----




Returns the default margin of the specified [Side](class_@globalscope.md).


----




Returns the [CanvasItem](class_canvasitem.md) that handles its [CanvasItem.NOTIFICATION_DRAW](class_canvasitem.md) or [CanvasItem._draw()](class_canvasitem.md) callback at this moment.


----




Returns the content margin offset for the specified [Side](class_@globalscope.md).

Positive values reduce size inwards, unlike [Control](class_control.md)'s margin values.


----




Returns the minimum size that this stylebox can be shrunk to.


----




Returns the "offset" of a stylebox. This helper function returns a value equivalent to `Vector2(style.get_margin(MARGIN_LEFT), style.get_margin(MARGIN_TOP))`.


----



|void| **set_content_margin**\ (\ margin\: [Side](class_@globalscope.md), offset\: [float](class_float.md)\ ) `🔗`

Sets the default value of the specified [Side](class_@globalscope.md) to `offset` pixels.


----



|void| **set_content_margin_all**\ (\ offset\: [float](class_float.md)\ ) `🔗`

Sets the default margin to `offset` pixels for all sides.


----




Test a position in a rectangle, return whether it passes the mask test.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [StyleBoxFlat](class_styleboxflat.md) · [StyleBoxTexture](class_styleboxtexture.md) · [LineEdit](class_lineedit.md) · [Tree](class_tree.md) · [float](class_float.md) · [RID](class_rid.md) · [Rect2](class_rect2.md) · [Vector2](class_vector2.md) · [bool](class_bool.md) · [@GlobalScope](class_@globalscope.md) · [CanvasItem](class_canvasitem.md) · [Button](class_button.md) · [RenderingServer](class_renderingserver.md) · [Control](class_control.md)
