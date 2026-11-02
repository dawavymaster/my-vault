---
title: "Godot 4.7 - FoldableContainer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_foldablecontainer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_foldablecontainer.rst) · [Unmodified local source](../../Source%20Files/classes/class_foldablecontainer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# FoldableContainer


**Inherits:** [Container](class_container.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A container that can be expanded/collapsed.



## Description


A container that can be expanded/collapsed, with a title that can be filled with controls, such as buttons. This is also called an accordion.

The title can be positioned at the top or bottom of the container. The container can be expanded or collapsed by clicking the title or by pressing `ui_accept` when focused. Child control nodes are hidden when the container is collapsed. Ignores non-control children.

A FoldableContainer can be grouped with other FoldableContainers so that only one of them can be opened at a time; see `foldable_group` and [FoldableGroup](https://docs.godotengine.org/en/4.7/classes/class_foldablegroup.html).



## Properties




```text
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`FocusMode<enum_Control_FocusMode>`                          | focus_mode                                                                                       | ``2`` (overrides :ref:`Control<class_Control_property_focus_mode>`)   |
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`FoldableGroup<class_FoldableGroup>`                         | :ref:`foldable_group<class_FoldableContainer_property_foldable_group>`                           |                                                                       |
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                           | :ref:`folded<class_FoldableContainer_property_folded>`                                           | ``false``                                                             |
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`String<class_String>`                                       | :ref:`language<class_FoldableContainer_property_language>`                                       | ``""``                                                                |
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`MouseFilter<enum_Control_MouseFilter>`                      | mouse_filter                                                                                     | ``0`` (overrides :ref:`Control<class_Control_property_mouse_filter>`) |
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`String<class_String>`                                       | :ref:`title<class_FoldableContainer_property_title>`                                             | ``""``                                                                |
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`HorizontalAlignment<enum_@GlobalScope_HorizontalAlignment>` | :ref:`title_alignment<class_FoldableContainer_property_title_alignment>`                         | ``0``                                                                 |
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`TitlePosition<enum_FoldableContainer_TitlePosition>`        | :ref:`title_position<class_FoldableContainer_property_title_position>`                           | ``0``                                                                 |
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`TextDirection<enum_Control_TextDirection>`                  | :ref:`title_text_direction<class_FoldableContainer_property_title_text_direction>`               | ``0``                                                                 |
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
| :ref:`OverrunBehavior<enum_TextServer_OverrunBehavior>`           | :ref:`title_text_overrun_behavior<class_FoldableContainer_property_title_text_overrun_behavior>` | ``0``                                                                 |
+-------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------+
```




## Methods




```text
+--------+-----------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`add_title_bar_control<class_FoldableContainer_method_add_title_bar_control>`\ (\ control\: :ref:`Control<class_Control>`\ )       |
+--------+-----------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`expand<class_FoldableContainer_method_expand>`\ (\ )                                                                              |
+--------+-----------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`fold<class_FoldableContainer_method_fold>`\ (\ )                                                                                  |
+--------+-----------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`remove_title_bar_control<class_FoldableContainer_method_remove_title_bar_control>`\ (\ control\: :ref:`Control<class_Control>`\ ) |
+--------+-----------------------------------------------------------------------------------------------------------------------------------------+
```




## Theme Properties




```text
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Color<class_Color>`         | :ref:`collapsed_font_color<class_FoldableContainer_theme_color_collapsed_font_color>`               | ``Color(1, 1, 1, 1)``             |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_color<class_FoldableContainer_theme_color_font_color>`                                   | ``Color(0.875, 0.875, 0.875, 1)`` |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_outline_color<class_FoldableContainer_theme_color_font_outline_color>`                   | ``Color(1, 1, 1, 1)``             |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Color<class_Color>`         | :ref:`hover_font_color<class_FoldableContainer_theme_color_hover_font_color>`                       | ``Color(0.95, 0.95, 0.95, 1)``    |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`int<class_int>`             | :ref:`h_separation<class_FoldableContainer_theme_constant_h_separation>`                            | ``2``                             |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`int<class_int>`             | :ref:`outline_size<class_FoldableContainer_theme_constant_outline_size>`                            | ``0``                             |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Font<class_Font>`           | :ref:`font<class_FoldableContainer_theme_font_font>`                                                |                                   |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`int<class_int>`             | :ref:`font_size<class_FoldableContainer_theme_font_size_font_size>`                                 |                                   |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`expanded_arrow<class_FoldableContainer_theme_icon_expanded_arrow>`                            |                                   |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`expanded_arrow_mirrored<class_FoldableContainer_theme_icon_expanded_arrow_mirrored>`          |                                   |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`folded_arrow<class_FoldableContainer_theme_icon_folded_arrow>`                                |                                   |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`folded_arrow_mirrored<class_FoldableContainer_theme_icon_folded_arrow_mirrored>`              |                                   |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`focus<class_FoldableContainer_theme_style_focus>`                                             |                                   |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`panel<class_FoldableContainer_theme_style_panel>`                                             |                                   |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`title_collapsed_hover_panel<class_FoldableContainer_theme_style_title_collapsed_hover_panel>` |                                   |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`title_collapsed_panel<class_FoldableContainer_theme_style_title_collapsed_panel>`             |                                   |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`title_hover_panel<class_FoldableContainer_theme_style_title_hover_panel>`                     |                                   |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`title_panel<class_FoldableContainer_theme_style_title_panel>`                                 |                                   |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------------------+
```



----



## Signals




**folding_changed**\ (\ is_folded\: [bool](class_bool.md)\ ) `🔗`

Emitted when the container is folded/expanded.


----



## Enumerations




enum **TitlePosition**: `🔗`




Makes the title appear at the top of the container.




Makes the title appear at the bottom of the container. Also makes all StyleBoxes flipped vertically.


----



## Property Descriptions






- |void| **set_foldable_group**\ (\ value\: [FoldableGroup](https://docs.godotengine.org/en/4.7/classes/class_foldablegroup.html)\ )
- [FoldableGroup](https://docs.godotengine.org/en/4.7/classes/class_foldablegroup.html) **get_foldable_group**\ (\ )

The [FoldableGroup](https://docs.godotengine.org/en/4.7/classes/class_foldablegroup.html) associated with the container. When multiple **FoldableContainer** nodes share the same group, only one of them is allowed to be unfolded.


----





- |void| **set_folded**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_folded**\ (\ )

If `true`, the container will become folded and will hide all its children.


----





- |void| **set_language**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_language**\ (\ )

Language code used for text shaping algorithms. If left empty, the current locale is used instead.


----





- |void| **set_title**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_title**\ (\ )

The container's title text.


----





- |void| **set_title_alignment**\ (\ value\: [HorizontalAlignment](class_@globalscope.md)\ )
- [HorizontalAlignment](class_@globalscope.md) **get_title_alignment**\ (\ )

Title's horizontal text alignment.


----





- |void| **set_title_position**\ (\ value\: `TitlePosition`\ )
- `TitlePosition` **get_title_position**\ (\ )

Title's position.


----





- |void| **set_title_text_direction**\ (\ value\: [TextDirection](class_control.md)\ )
- [TextDirection](class_control.md) **get_title_text_direction**\ (\ )

Title text writing direction.


----





- |void| **set_title_text_overrun_behavior**\ (\ value\: [OverrunBehavior](class_textserver.md)\ )
- [OverrunBehavior](class_textserver.md) **get_title_text_overrun_behavior**\ (\ )

Defines the behavior of the title when the text is longer than the available space.


----



## Method Descriptions




|void| **add_title_bar_control**\ (\ control\: [Control](class_control.md)\ ) `🔗`

Adds a [Control](class_control.md) that will be placed next to the container's title, obscuring the clickable area. Prime usage is adding [Button](class_button.md) nodes, but it can be any [Control](class_control.md).

The control will be added as a child of this container and removed from previous parent if necessary. The controls will be placed aligned to the right, with the first added control being the leftmost one.


----



|void| **expand**\ (\ ) `🔗`

Expands the container and emits `folding_changed`.


----



|void| **fold**\ (\ ) `🔗`

Folds the container and emits `folding_changed`.


----



|void| **remove_title_bar_control**\ (\ control\: [Control](class_control.md)\ ) `🔗`

Removes a [Control](class_control.md) added with `add_title_bar_control()`. The node is not freed automatically, you need to use [Node.queue_free()](class_node.md).


----



## Theme Property Descriptions





The title's font color when collapsed.


----




The title's font color when expanded.


----




The title's font outline color.


----




The title's font hover color.


----




The horizontal separation between the title's icon and text, and between title bar controls.


----




The title's font outline size.


----




The title's font.


----




The title's font size.


----




The title's icon used when expanded.


----




The title's icon used when expanded (for bottom title).


----




The title's icon used when folded (for left-to-right layouts).


----




The title's icon used when collapsed (for right-to-left layouts).


----




Background used when **FoldableContainer** has GUI focus. The `focus` [StyleBox](class_stylebox.md) is displayed *over* the base [StyleBox](class_stylebox.md), so a partially transparent [StyleBox](class_stylebox.md) should be used to ensure the base [StyleBox](class_stylebox.md) remains visible. A [StyleBox](class_stylebox.md) that represents an outline or an underline works well for this purpose. To disable the focus visual effect, assign a [StyleBoxEmpty](https://docs.godotengine.org/en/4.7/classes/class_styleboxempty.html) resource. Note that disabling the focus visual effect will harm keyboard/controller navigation usability, so this is not recommended for accessibility reasons.


----




Default background for the **FoldableContainer**.


----




Background used when the mouse cursor enters the title's area when collapsed.


----




Default background for the **FoldableContainer**'s title when collapsed.


----




Background used when the mouse cursor enters the title's area when expanded.


----




Default background for the **FoldableContainer**'s title when expanded.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Container](class_container.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [bool](class_bool.md) · [String](class_string.md) · [@GlobalScope](class_@globalscope.md) · [TextServer](class_textserver.md) · [Color](class_color.md) · [int](class_int.md) · [Font](class_font.md) · [Texture2D](class_texture2d.md) · [StyleBox](class_stylebox.md) · [Button](class_button.md)
