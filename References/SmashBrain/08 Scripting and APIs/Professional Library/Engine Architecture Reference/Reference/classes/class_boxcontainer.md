---
title: "Godot 4.7 - BoxContainer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_boxcontainer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_boxcontainer.rst) · [Unmodified local source](../../Source%20Files/classes/class_boxcontainer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# BoxContainer


**Inherits:** [Container](class_container.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [HBoxContainer](https://docs.godotengine.org/en/4.7/classes/class_hboxcontainer.html), [VBoxContainer](https://docs.godotengine.org/en/4.7/classes/class_vboxcontainer.html)

A container that arranges its child controls horizontally or vertically.



## Description


A container that arranges its child controls horizontally or vertically, rearranging them automatically when their minimum size changes.



## Tutorials


- [Using Containers](../tutorials/ui/gui_containers.md)



## Properties




```text
+-------------------------------------------------------+---------------------------------------------------------+-----------+
| :ref:`AlignmentMode<enum_BoxContainer_AlignmentMode>` | :ref:`alignment<class_BoxContainer_property_alignment>` | ``0``     |
+-------------------------------------------------------+---------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                               | :ref:`vertical<class_BoxContainer_property_vertical>`   | ``false`` |
+-------------------------------------------------------+---------------------------------------------------------+-----------+
```




## Methods




```text
+-------------------------------+------------------------------------------------------------------------------------------------+
| :ref:`Control<class_Control>` | :ref:`add_spacer<class_BoxContainer_method_add_spacer>`\ (\ begin\: :ref:`bool<class_bool>`\ ) |
+-------------------------------+------------------------------------------------------------------------------------------------+
```




## Theme Properties




```text
+-----------------------+-----------------------------------------------------------------+-------+
| :ref:`int<class_int>` | :ref:`separation<class_BoxContainer_theme_constant_separation>` | ``4`` |
+-----------------------+-----------------------------------------------------------------+-------+
```



----



## Enumerations




enum **AlignmentMode**: `🔗`




The child controls will be arranged at the beginning of the container, i.e. top if orientation is vertical, left if orientation is horizontal (right for RTL layout).




The child controls will be centered in the container.




The child controls will be arranged at the end of the container, i.e. bottom if orientation is vertical, right if orientation is horizontal (left for RTL layout).


----



## Property Descriptions






- |void| **set_alignment**\ (\ value\: `AlignmentMode`\ )
- `AlignmentMode` **get_alignment**\ (\ )

The alignment of the container's children (must be one of `ALIGNMENT_BEGIN`, `ALIGNMENT_CENTER`, or `ALIGNMENT_END`).


----





- |void| **set_vertical**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_vertical**\ (\ )

If `true`, the **BoxContainer** will arrange its children vertically, rather than horizontally.

Can't be changed when using [HBoxContainer](https://docs.godotengine.org/en/4.7/classes/class_hboxcontainer.html) and [VBoxContainer](https://docs.godotengine.org/en/4.7/classes/class_vboxcontainer.html).


----



## Method Descriptions





Adds a [Control](class_control.md) node to the box as a spacer. If `begin` is `true`, it will insert the [Control](class_control.md) node in front of all other children.


----



## Theme Property Descriptions





The space between the **BoxContainer**'s elements, in pixels.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Container](class_container.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [bool](class_bool.md) · [int](class_int.md) · [Using Containers](../tutorials/ui/gui_containers.md)
