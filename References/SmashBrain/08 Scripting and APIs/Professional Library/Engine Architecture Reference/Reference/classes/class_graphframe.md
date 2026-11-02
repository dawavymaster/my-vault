---
title: "Godot 4.7 - GraphFrame"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_graphframe.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_graphframe.rst) · [Unmodified local source](../../Source%20Files/classes/class_graphframe.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GraphFrame


**Inherits:** [GraphElement](class_graphelement.md) **<** [Container](class_container.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

GraphFrame is a special [GraphElement](class_graphelement.md) that can be used to organize other [GraphElement](class_graphelement.md)\ s inside a [GraphEdit](class_graphedit.md).



## Description


GraphFrame is a special [GraphElement](class_graphelement.md) to which other [GraphElement](class_graphelement.md)\ s can be attached. It can be configured to automatically resize to enclose all attached [GraphElement](class_graphelement.md)\ s. If the frame is moved, all the attached [GraphElement](class_graphelement.md)\ s inside it will be moved as well.

A GraphFrame is always kept behind the connection layer and other [GraphElement](class_graphelement.md)\ s inside a [GraphEdit](class_graphedit.md).



## Properties




```text
+----------------------------------------------+-------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`bool<class_bool>`                      | :ref:`autoshrink_enabled<class_GraphFrame_property_autoshrink_enabled>` | ``true``                                                              |
+----------------------------------------------+-------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`int<class_int>`                        | :ref:`autoshrink_margin<class_GraphFrame_property_autoshrink_margin>`   | ``40``                                                                |
+----------------------------------------------+-------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`int<class_int>`                        | :ref:`drag_margin<class_GraphFrame_property_drag_margin>`               | ``16``                                                                |
+----------------------------------------------+-------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`MouseFilter<enum_Control_MouseFilter>` | mouse_filter                                                            | ``0`` (overrides :ref:`Control<class_Control_property_mouse_filter>`) |
+----------------------------------------------+-------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`Color<class_Color>`                    | :ref:`tint_color<class_GraphFrame_property_tint_color>`                 | ``Color(0.3, 0.3, 0.3, 0.75)``                                        |
+----------------------------------------------+-------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`bool<class_bool>`                      | :ref:`tint_color_enabled<class_GraphFrame_property_tint_color_enabled>` | ``false``                                                             |
+----------------------------------------------+-------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`String<class_String>`                  | :ref:`title<class_GraphFrame_property_title>`                           | ``""``                                                                |
+----------------------------------------------+-------------------------------------------------------------------------+-----------------------------------------------------------------------+
```




## Methods




```text
+-------------------------------------------+---------------------------------------------------------------------------+
| :ref:`HBoxContainer<class_HBoxContainer>` | :ref:`get_titlebar_hbox<class_GraphFrame_method_get_titlebar_hbox>`\ (\ ) |
+-------------------------------------------+---------------------------------------------------------------------------+
```




## Theme Properties




```text
+---------------------------------+--------------------------------------------------------------------------+-----------------------------------+
| :ref:`Color<class_Color>`       | :ref:`resizer_color<class_GraphFrame_theme_color_resizer_color>`         | ``Color(0.875, 0.875, 0.875, 1)`` |
+---------------------------------+--------------------------------------------------------------------------+-----------------------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`panel<class_GraphFrame_theme_style_panel>`                         |                                   |
+---------------------------------+--------------------------------------------------------------------------+-----------------------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`panel_selected<class_GraphFrame_theme_style_panel_selected>`       |                                   |
+---------------------------------+--------------------------------------------------------------------------+-----------------------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`titlebar<class_GraphFrame_theme_style_titlebar>`                   |                                   |
+---------------------------------+--------------------------------------------------------------------------+-----------------------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`titlebar_selected<class_GraphFrame_theme_style_titlebar_selected>` |                                   |
+---------------------------------+--------------------------------------------------------------------------+-----------------------------------+
```



----



## Signals




**autoshrink_changed**\ (\ ) `🔗`

Emitted when `autoshrink_enabled` or `autoshrink_margin` changes.


----



## Property Descriptions






- |void| **set_autoshrink_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_autoshrink_enabled**\ (\ )

If `true`, the frame's rect will be adjusted automatically to enclose all attached [GraphElement](class_graphelement.md)\ s.


----





- |void| **set_autoshrink_margin**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_autoshrink_margin**\ (\ )

The margin around the attached nodes that is used to calculate the size of the frame when `autoshrink_enabled` is `true`.


----





- |void| **set_drag_margin**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_drag_margin**\ (\ )

The margin inside the frame that can be used to drag the frame.


----





- |void| **set_tint_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_tint_color**\ (\ )

The color of the frame when `tint_color_enabled` is `true`.


----





- |void| **set_tint_color_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_tint_color_enabled**\ (\ )

If `true`, the tint color will be used to tint the frame.


----





- |void| **set_title**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_title**\ (\ )

Title of the frame.


----



## Method Descriptions





Returns the [HBoxContainer](https://docs.godotengine.org/en/4.7/classes/class_hboxcontainer.html) used for the title bar, only containing a [Label](class_label.md) for displaying the title by default.

This can be used to add custom controls to the title bar such as option or close buttons.


----



## Theme Property Descriptions





The color modulation applied to the resizer icon.


----




The default [StyleBox](class_stylebox.md) used for the background of the **GraphFrame**.


----




The [StyleBox](class_stylebox.md) used for the background of the **GraphFrame** when it is selected.


----




The [StyleBox](class_stylebox.md) used for the title bar of the **GraphFrame**.


----




The [StyleBox](class_stylebox.md) used for the title bar of the **GraphFrame** when it is selected.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [GraphElement](class_graphelement.md) · [Container](class_container.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [GraphEdit](class_graphedit.md) · [bool](class_bool.md) · [int](class_int.md) · [Color](class_color.md) · [String](class_string.md) · [StyleBox](class_stylebox.md) · [Label](class_label.md)
