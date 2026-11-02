---
title: "Godot 4.7 - ScrollBar"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_scrollbar.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_scrollbar.rst) · [Unmodified local source](../../Source%20Files/classes/class_scrollbar.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ScrollBar


**Inherits:** [Range](class_range.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [HScrollBar](https://docs.godotengine.org/en/4.7/classes/class_hscrollbar.html), [VScrollBar](https://docs.godotengine.org/en/4.7/classes/class_vscrollbar.html)

Abstract base class for scrollbars.



## Description


Abstract base class for scrollbars, typically used to navigate through content that extends beyond the visible area of a control. Scrollbars are [Range](class_range.md)-based controls.



## Properties




```text
+------------------------------------------+----------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`float<class_float>`                | :ref:`custom_step<class_ScrollBar_property_custom_step>` | ``-1.0``                                                            |
+------------------------------------------+----------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`FocusMode<enum_Control_FocusMode>` | focus_mode                                               | ``3`` (overrides :ref:`Control<class_Control_property_focus_mode>`) |
+------------------------------------------+----------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`float<class_float>`                | step                                                     | ``0.0`` (overrides :ref:`Range<class_Range_property_step>`)         |
+------------------------------------------+----------------------------------------------------------+---------------------------------------------------------------------+
```




## Theme Properties




```text
+-----------------------------------+----------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`decrement<class_ScrollBar_theme_icon_decrement>`                     |
+-----------------------------------+----------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`decrement_highlight<class_ScrollBar_theme_icon_decrement_highlight>` |
+-----------------------------------+----------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`decrement_pressed<class_ScrollBar_theme_icon_decrement_pressed>`     |
+-----------------------------------+----------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`increment<class_ScrollBar_theme_icon_increment>`                     |
+-----------------------------------+----------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`increment_highlight<class_ScrollBar_theme_icon_increment_highlight>` |
+-----------------------------------+----------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`increment_pressed<class_ScrollBar_theme_icon_increment_pressed>`     |
+-----------------------------------+----------------------------------------------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`grabber<class_ScrollBar_theme_style_grabber>`                        |
+-----------------------------------+----------------------------------------------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`grabber_highlight<class_ScrollBar_theme_style_grabber_highlight>`    |
+-----------------------------------+----------------------------------------------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`grabber_pressed<class_ScrollBar_theme_style_grabber_pressed>`        |
+-----------------------------------+----------------------------------------------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`scroll<class_ScrollBar_theme_style_scroll>`                          |
+-----------------------------------+----------------------------------------------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`scroll_focus<class_ScrollBar_theme_style_scroll_focus>`              |
+-----------------------------------+----------------------------------------------------------------------------+
```



----



## Signals




**scrolling**\ (\ ) `🔗`

Emitted when the scrollbar is being scrolled.


----



## Property Descriptions






- |void| **set_custom_step**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_custom_step**\ (\ )

Overrides the step used when clicking increment and decrement buttons or when using arrow keys when the **ScrollBar** is focused.


----



## Theme Property Descriptions





Icon used as a button to scroll the **ScrollBar** left/up. Supports custom step using the `custom_step` property.


----




Displayed when the mouse cursor hovers over the decrement button.


----




Displayed when the decrement button is being pressed.


----




Icon used as a button to scroll the **ScrollBar** right/down. Supports custom step using the `custom_step` property.


----




Displayed when the mouse cursor hovers over the increment button.


----




Displayed when the increment button is being pressed.


----




Used as texture for the grabber, the draggable element representing current scroll.


----




Used when the mouse hovers over the grabber.


----




Used when the grabber is being dragged.


----




Used as background of this **ScrollBar**.


----




Used as background when the **ScrollBar** has the GUI focus.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Range](class_range.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [float](class_float.md) · [Texture2D](class_texture2d.md) · [StyleBox](class_stylebox.md)
