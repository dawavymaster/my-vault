---
title: "Godot 4.7 - FlowContainer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_flowcontainer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_flowcontainer.rst) · [Unmodified local source](../../Source%20Files/classes/class_flowcontainer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# FlowContainer


**Inherits:** [Container](class_container.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [HFlowContainer](https://docs.godotengine.org/en/4.7/classes/class_hflowcontainer.html), [VFlowContainer](https://docs.godotengine.org/en/4.7/classes/class_vflowcontainer.html)

A container that arranges its child controls horizontally or vertically and wraps them around at the borders.



## Description


A container that arranges its child controls horizontally or vertically and wraps them around at the borders. This is similar to how text in a book wraps around when no more words can fit on a line.



## Tutorials


- [Using Containers](../tutorials/ui/gui_containers.md)



## Properties




```text
+------------------------------------------------------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`AlignmentMode<enum_FlowContainer_AlignmentMode>`                 | :ref:`alignment<class_FlowContainer_property_alignment>`                     | ``0``     |
+------------------------------------------------------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`LastWrapAlignmentMode<enum_FlowContainer_LastWrapAlignmentMode>` | :ref:`last_wrap_alignment<class_FlowContainer_property_last_wrap_alignment>` | ``0``     |
+------------------------------------------------------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                                | :ref:`reverse_fill<class_FlowContainer_property_reverse_fill>`               | ``false`` |
+------------------------------------------------------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                                | :ref:`vertical<class_FlowContainer_property_vertical>`                       | ``false`` |
+------------------------------------------------------------------------+------------------------------------------------------------------------------+-----------+
```




## Methods




```text
+-----------------------+--------------------------------------------------------------------------------+
| :ref:`int<class_int>` | :ref:`get_line_count<class_FlowContainer_method_get_line_count>`\ (\ ) |const| |
+-----------------------+--------------------------------------------------------------------------------+
```




## Theme Properties




```text
+-----------------------+----------------------------------------------------------------------+-------+
| :ref:`int<class_int>` | :ref:`h_separation<class_FlowContainer_theme_constant_h_separation>` | ``4`` |
+-----------------------+----------------------------------------------------------------------+-------+
| :ref:`int<class_int>` | :ref:`v_separation<class_FlowContainer_theme_constant_v_separation>` | ``4`` |
+-----------------------+----------------------------------------------------------------------+-------+
```



----



## Enumerations




enum **AlignmentMode**: `🔗`




The child controls will be arranged at the beginning of the container, i.e. top if orientation is vertical, left if orientation is horizontal (right for RTL layout).




The child controls will be centered in the container.




The child controls will be arranged at the end of the container, i.e. bottom if orientation is vertical, right if orientation is horizontal (left for RTL layout).


----



enum **LastWrapAlignmentMode**: `🔗`




The last partially filled row or column will wrap aligned to the previous row or column in accordance with `alignment`.




The last partially filled row or column will wrap aligned to the beginning of the previous row or column.




The last partially filled row or column will wrap aligned to the center of the previous row or column.




The last partially filled row or column will wrap aligned to the end of the previous row or column.


----



## Property Descriptions






- |void| **set_alignment**\ (\ value\: `AlignmentMode`\ )
- `AlignmentMode` **get_alignment**\ (\ )

The alignment of the container's children (must be one of `ALIGNMENT_BEGIN`, `ALIGNMENT_CENTER`, or `ALIGNMENT_END`).


----





- |void| **set_last_wrap_alignment**\ (\ value\: `LastWrapAlignmentMode`\ )
- `LastWrapAlignmentMode` **get_last_wrap_alignment**\ (\ )

The wrap behavior of the last, partially filled row or column (must be one of `LAST_WRAP_ALIGNMENT_INHERIT`, `LAST_WRAP_ALIGNMENT_BEGIN`, `LAST_WRAP_ALIGNMENT_CENTER`, or `LAST_WRAP_ALIGNMENT_END`).


----





- |void| **set_reverse_fill**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_reverse_fill**\ (\ )

If `true`, reverses fill direction. Horizontal **FlowContainer**\ s will fill rows bottom to top, vertical **FlowContainer**\ s will fill columns right to left.

When using a vertical **FlowContainer** with a right to left [Control.layout_direction](class_control.md), columns will fill left to right instead.


----





- |void| **set_vertical**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_vertical**\ (\ )

If `true`, the **FlowContainer** will arrange its children vertically, rather than horizontally.

Can't be changed when using [HFlowContainer](https://docs.godotengine.org/en/4.7/classes/class_hflowcontainer.html) and [VFlowContainer](https://docs.godotengine.org/en/4.7/classes/class_vflowcontainer.html).


----



## Method Descriptions





Returns the current line count.


----



## Theme Property Descriptions





The horizontal separation of child nodes.


----




The vertical separation of child nodes.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Container](class_container.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [bool](class_bool.md) · [int](class_int.md) · [Using Containers](../tutorials/ui/gui_containers.md)
