---
title: "Godot 4.7 - ProgressBar"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_progressbar.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_progressbar.rst) · [Unmodified local source](../../Source%20Files/classes/class_progressbar.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ProgressBar


**Inherits:** [Range](class_range.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A control used for visual representation of a percentage.



## Description


A control used for visual representation of a percentage. Shows the fill percentage in the center. Can also be used to show indeterminate progress. For more fill modes, use [TextureProgressBar](class_textureprogressbar.md) instead.



## Properties




```text
+-------------------------+----------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>` | :ref:`editor_preview_indeterminate<class_ProgressBar_property_editor_preview_indeterminate>` |           |
+-------------------------+----------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`   | :ref:`fill_mode<class_ProgressBar_property_fill_mode>`                                       | ``0``     |
+-------------------------+----------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>` | :ref:`indeterminate<class_ProgressBar_property_indeterminate>`                               | ``false`` |
+-------------------------+----------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>` | :ref:`show_percentage<class_ProgressBar_property_show_percentage>`                           | ``true``  |
+-------------------------+----------------------------------------------------------------------------------------------+-----------+
```




## Theme Properties




```text
+---------------------------------+-----------------------------------------------------------------------------+--------------------------------+
| :ref:`Color<class_Color>`       | :ref:`font_color<class_ProgressBar_theme_color_font_color>`                 | ``Color(0.95, 0.95, 0.95, 1)`` |
+---------------------------------+-----------------------------------------------------------------------------+--------------------------------+
| :ref:`Color<class_Color>`       | :ref:`font_outline_color<class_ProgressBar_theme_color_font_outline_color>` | ``Color(0, 0, 0, 1)``          |
+---------------------------------+-----------------------------------------------------------------------------+--------------------------------+
| :ref:`int<class_int>`           | :ref:`outline_size<class_ProgressBar_theme_constant_outline_size>`          | ``0``                          |
+---------------------------------+-----------------------------------------------------------------------------+--------------------------------+
| :ref:`Font<class_Font>`         | :ref:`font<class_ProgressBar_theme_font_font>`                              |                                |
+---------------------------------+-----------------------------------------------------------------------------+--------------------------------+
| :ref:`int<class_int>`           | :ref:`font_size<class_ProgressBar_theme_font_size_font_size>`               |                                |
+---------------------------------+-----------------------------------------------------------------------------+--------------------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`background<class_ProgressBar_theme_style_background>`                 |                                |
+---------------------------------+-----------------------------------------------------------------------------+--------------------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`fill<class_ProgressBar_theme_style_fill>`                             |                                |
+---------------------------------+-----------------------------------------------------------------------------+--------------------------------+
```



----



## Enumerations




enum **FillMode**: `🔗`




The progress bar fills from begin to end horizontally, according to the language direction. If [Control.is_layout_rtl()](class_control.md) returns `false`, it fills from left to right, and if it returns `true`, it fills from right to left.




The progress bar fills from end to begin horizontally, according to the language direction. If [Control.is_layout_rtl()](class_control.md) returns `false`, it fills from right to left, and if it returns `true`, it fills from left to right.




The progress fills from top to bottom.




The progress fills from bottom to top.


----



## Property Descriptions






- |void| **set_editor_preview_indeterminate**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_editor_preview_indeterminate_enabled**\ (\ )

If `false`, the `indeterminate` animation will be paused in the editor.


----





- |void| **set_fill_mode**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_fill_mode**\ (\ )

The fill direction. See `FillMode` for possible values.


----





- |void| **set_indeterminate**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_indeterminate**\ (\ )

When set to `true`, the progress bar indicates that something is happening with an animation, but does not show the fill percentage or value.


----





- |void| **set_show_percentage**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_percentage_shown**\ (\ )

If `true`, the fill percentage is displayed on the bar.


----



## Theme Property Descriptions





The color of the text.


----




The tint of text outline of the **ProgressBar**.


----




The size of the text outline.

**Note:** If using a font with [FontFile.multichannel_signed_distance_field](class_fontfile.md) enabled, its [FontFile.msdf_pixel_range](class_fontfile.md) must be set to at least *twice* the value of `outline_size` for outline rendering to look correct. Otherwise, the outline may appear to be cut off earlier than intended.


----




Font used to draw the fill percentage if `show_percentage` is `true`.


----




Font size used to draw the fill percentage if `show_percentage` is `true`.


----




The style of the background.


----




The style of the progress (i.e. the part that fills the bar).

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Range](class_range.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [TextureProgressBar](class_textureprogressbar.md) · [bool](class_bool.md) · [int](class_int.md) · [Color](class_color.md) · [Font](class_font.md) · [StyleBox](class_stylebox.md) · [FontFile](class_fontfile.md)
