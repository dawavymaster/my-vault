---
title: "Godot 4.7 - AspectRatioContainer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_aspectratiocontainer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_aspectratiocontainer.rst) · [Unmodified local source](../../Source%20Files/classes/class_aspectratiocontainer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AspectRatioContainer


**Inherits:** [Container](class_container.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A container that preserves the proportions of its child controls.



## Description


A container type that arranges its child controls in a way that preserves their proportions automatically when the container is resized. Useful when a container has a dynamic size and the child nodes must adjust their sizes accordingly without losing their aspect ratios.



## Tutorials


- [Using Containers](../tutorials/ui/gui_containers.md)



## Properties




```text
+---------------------------------------------------------------+---------------------------------------------------------------------------------------+---------+
| :ref:`AlignmentMode<enum_AspectRatioContainer_AlignmentMode>` | :ref:`alignment_horizontal<class_AspectRatioContainer_property_alignment_horizontal>` | ``1``   |
+---------------------------------------------------------------+---------------------------------------------------------------------------------------+---------+
| :ref:`AlignmentMode<enum_AspectRatioContainer_AlignmentMode>` | :ref:`alignment_vertical<class_AspectRatioContainer_property_alignment_vertical>`     | ``1``   |
+---------------------------------------------------------------+---------------------------------------------------------------------------------------+---------+
| :ref:`float<class_float>`                                     | :ref:`ratio<class_AspectRatioContainer_property_ratio>`                               | ``1.0`` |
+---------------------------------------------------------------+---------------------------------------------------------------------------------------+---------+
| :ref:`StretchMode<enum_AspectRatioContainer_StretchMode>`     | :ref:`stretch_mode<class_AspectRatioContainer_property_stretch_mode>`                 | ``2``   |
+---------------------------------------------------------------+---------------------------------------------------------------------------------------+---------+
```



----



## Enumerations




enum **StretchMode**: `🔗`




The height of child controls is automatically adjusted based on the width of the container.




The width of child controls is automatically adjusted based on the height of the container.




The bounding rectangle of child controls is automatically adjusted to fit inside the container while keeping the aspect ratio.




The width and height of child controls is automatically adjusted to make their bounding rectangle cover the entire area of the container while keeping the aspect ratio.

When the bounding rectangle of child controls exceed the container's size and [Control.clip_contents](class_control.md) is enabled, this allows to show only the container's area restricted by its own bounding rectangle.


----



enum **AlignmentMode**: `🔗`




Aligns child controls with the beginning (left or top) of the container.




Aligns child controls with the center of the container.




Aligns child controls with the end (right or bottom) of the container.


----



## Property Descriptions






- |void| **set_alignment_horizontal**\ (\ value\: `AlignmentMode`\ )
- `AlignmentMode` **get_alignment_horizontal**\ (\ )

Specifies the horizontal relative position of child controls.


----





- |void| **set_alignment_vertical**\ (\ value\: `AlignmentMode`\ )
- `AlignmentMode` **get_alignment_vertical**\ (\ )

Specifies the vertical relative position of child controls.


----





- |void| **set_ratio**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_ratio**\ (\ )

The aspect ratio to enforce on child controls. This is the width divided by the height. The ratio depends on the `stretch_mode`.


----





- |void| **set_stretch_mode**\ (\ value\: `StretchMode`\ )
- `StretchMode` **get_stretch_mode**\ (\ )

The stretch mode used to align child controls.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Container](class_container.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [float](class_float.md) · [Using Containers](../tutorials/ui/gui_containers.md)
