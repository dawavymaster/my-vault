---
title: "Godot 4.7 - Slider"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_slider.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_slider.rst) · [Unmodified local source](../../Source%20Files/classes/class_slider.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Slider


**Inherits:** [Range](class_range.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [HSlider](https://docs.godotengine.org/en/4.7/classes/class_hslider.html), [VSlider](https://docs.godotengine.org/en/4.7/classes/class_vslider.html)

Abstract base class for sliders.



## Description


Abstract base class for sliders, used to adjust a value by moving a grabber along a horizontal or vertical axis. Sliders are [Range](class_range.md)-based controls.



## Properties




```text
+-----------------------------------------------+-----------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                       | :ref:`editable<class_Slider_property_editable>`                 | ``true``                                                            |
+-----------------------------------------------+-----------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`FocusMode<enum_Control_FocusMode>`      | focus_mode                                                      | ``2`` (overrides :ref:`Control<class_Control_property_focus_mode>`) |
+-----------------------------------------------+-----------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                       | :ref:`scrollable<class_Slider_property_scrollable>`             | ``true``                                                            |
+-----------------------------------------------+-----------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`float<class_float>`                     | step                                                            | ``1.0`` (overrides :ref:`Range<class_Range_property_step>`)         |
+-----------------------------------------------+-----------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`int<class_int>`                         | :ref:`tick_count<class_Slider_property_tick_count>`             | ``0``                                                               |
+-----------------------------------------------+-----------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                       | :ref:`ticks_on_borders<class_Slider_property_ticks_on_borders>` | ``false``                                                           |
+-----------------------------------------------+-----------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`TickPosition<enum_Slider_TickPosition>` | :ref:`ticks_position<class_Slider_property_ticks_position>`     | ``0``                                                               |
+-----------------------------------------------+-----------------------------------------------------------------+---------------------------------------------------------------------+
```




## Theme Properties




```text
+-----------------------------------+--------------------------------------------------------------------------------+-------+
| :ref:`int<class_int>`             | :ref:`center_grabber<class_Slider_theme_constant_center_grabber>`              | ``0`` |
+-----------------------------------+--------------------------------------------------------------------------------+-------+
| :ref:`int<class_int>`             | :ref:`grabber_offset<class_Slider_theme_constant_grabber_offset>`              | ``0`` |
+-----------------------------------+--------------------------------------------------------------------------------+-------+
| :ref:`int<class_int>`             | :ref:`tick_offset<class_Slider_theme_constant_tick_offset>`                    | ``0`` |
+-----------------------------------+--------------------------------------------------------------------------------+-------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`grabber<class_Slider_theme_icon_grabber>`                                |       |
+-----------------------------------+--------------------------------------------------------------------------------+-------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`grabber_disabled<class_Slider_theme_icon_grabber_disabled>`              |       |
+-----------------------------------+--------------------------------------------------------------------------------+-------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`grabber_highlight<class_Slider_theme_icon_grabber_highlight>`            |       |
+-----------------------------------+--------------------------------------------------------------------------------+-------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`tick<class_Slider_theme_icon_tick>`                                      |       |
+-----------------------------------+--------------------------------------------------------------------------------+-------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`grabber_area<class_Slider_theme_style_grabber_area>`                     |       |
+-----------------------------------+--------------------------------------------------------------------------------+-------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`grabber_area_highlight<class_Slider_theme_style_grabber_area_highlight>` |       |
+-----------------------------------+--------------------------------------------------------------------------------+-------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`slider<class_Slider_theme_style_slider>`                                 |       |
+-----------------------------------+--------------------------------------------------------------------------------+-------+
```



----



## Signals




**drag_ended**\ (\ value_changed\: [bool](class_bool.md)\ ) `🔗`

Emitted when the grabber stops being dragged. If `value_changed` is `true`, [Range.value](class_range.md) is different from the value when the dragging was started.


----



**drag_started**\ (\ ) `🔗`

Emitted when the grabber starts being dragged. This is emitted before the corresponding [Range.value_changed](class_range.md) signal.


----



## Enumerations




enum **TickPosition**: `🔗`




Places the ticks at the bottom of the [HSlider](https://docs.godotengine.org/en/4.7/classes/class_hslider.html), or right of the [VSlider](https://docs.godotengine.org/en/4.7/classes/class_vslider.html).




Places the ticks at the top of the [HSlider](https://docs.godotengine.org/en/4.7/classes/class_hslider.html), or left of the [VSlider](https://docs.godotengine.org/en/4.7/classes/class_vslider.html).




Places the ticks at the both sides of the slider.




Places the ticks at the center of the slider.


----



## Property Descriptions






- |void| **set_editable**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_editable**\ (\ )

If `true`, the slider can be interacted with. If `false`, the value can be changed only by code.


----





- |void| **set_scrollable**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_scrollable**\ (\ )

If `true`, the value can be changed using the mouse wheel.


----





- |void| **set_ticks**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_ticks**\ (\ )

Number of ticks displayed on the slider, including border ticks. Ticks are uniformly-distributed value markers.


----





- |void| **set_ticks_on_borders**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_ticks_on_borders**\ (\ )

If `true`, the slider will display ticks for minimum and maximum values.


----





- |void| **set_ticks_position**\ (\ value\: `TickPosition`\ )
- `TickPosition` **get_ticks_position**\ (\ )

Sets the position of the ticks. See `TickPosition` for details.


----



## Theme Property Descriptions





Boolean constant. If `1`, the grabber texture size will be ignored and it will fit within slider's bounds based only on its center position.


----




Vertical or horizontal offset of the grabber.


----




Vertical or horizontal offset of the ticks. The offset is reversed for top or left ticks.


----




The texture for the grabber (the draggable element).


----




The texture for the grabber when it's disabled.


----




The texture for the grabber when it's focused.


----




The texture for the ticks, visible when `tick_count` is greater than 0.


----




The background of the area to the left or bottom of the grabber.


----




The background of the area to the left or bottom of the grabber that displays when it's being hovered or focused.


----




The background for the whole slider. Affects the height or width of the `grabber_area`.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Range](class_range.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [bool](class_bool.md) · [float](class_float.md) · [int](class_int.md) · [Texture2D](class_texture2d.md) · [StyleBox](class_stylebox.md)
