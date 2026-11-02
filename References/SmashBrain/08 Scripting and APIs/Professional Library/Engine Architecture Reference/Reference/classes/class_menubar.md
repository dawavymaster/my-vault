---
title: "Godot 4.7 - MenuBar"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_menubar.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_menubar.rst) · [Unmodified local source](../../Source%20Files/classes/class_menubar.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# MenuBar


**Inherits:** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A horizontal menu bar that creates a menu for each [PopupMenu](class_popupmenu.md) child.



## Description


A horizontal menu bar that creates a menu for each [PopupMenu](class_popupmenu.md) child. New items are created by adding [PopupMenu](class_popupmenu.md)\ s to this node. Item title is determined by [Window.title](class_window.md), or node name if [Window.title](class_window.md) is empty. Item title can be overridden using `set_menu_title()`.



## Properties




```text
+--------------------------------------------------+----------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                          | :ref:`flat<class_MenuBar_property_flat>`                             | ``false``                                                           |
+--------------------------------------------------+----------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`FocusMode<enum_Control_FocusMode>`         | focus_mode                                                           | ``3`` (overrides :ref:`Control<class_Control_property_focus_mode>`) |
+--------------------------------------------------+----------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`String<class_String>`                      | :ref:`language<class_MenuBar_property_language>`                     | ``""``                                                              |
+--------------------------------------------------+----------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                          | :ref:`prefer_global_menu<class_MenuBar_property_prefer_global_menu>` | ``true``                                                            |
+--------------------------------------------------+----------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`int<class_int>`                            | :ref:`start_index<class_MenuBar_property_start_index>`               | ``-1``                                                              |
+--------------------------------------------------+----------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                          | :ref:`switch_on_hover<class_MenuBar_property_switch_on_hover>`       | ``true``                                                            |
+--------------------------------------------------+----------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`TextDirection<enum_Control_TextDirection>` | :ref:`text_direction<class_MenuBar_property_text_direction>`         | ``0``                                                               |
+--------------------------------------------------+----------------------------------------------------------------------+---------------------------------------------------------------------+
```




## Methods




```text
+-----------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`             | :ref:`get_menu_count<class_MenuBar_method_get_menu_count>`\ (\ ) |const|                                                                  |
+-----------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PopupMenu<class_PopupMenu>` | :ref:`get_menu_popup<class_MenuBar_method_get_menu_popup>`\ (\ menu\: :ref:`int<class_int>`\ ) |const|                                    |
+-----------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`       | :ref:`get_menu_title<class_MenuBar_method_get_menu_title>`\ (\ menu\: :ref:`int<class_int>`\ ) |const|                                    |
+-----------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`       | :ref:`get_menu_tooltip<class_MenuBar_method_get_menu_tooltip>`\ (\ menu\: :ref:`int<class_int>`\ ) |const|                                |
+-----------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`           | :ref:`is_menu_disabled<class_MenuBar_method_is_menu_disabled>`\ (\ menu\: :ref:`int<class_int>`\ ) |const|                                |
+-----------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`           | :ref:`is_menu_hidden<class_MenuBar_method_is_menu_hidden>`\ (\ menu\: :ref:`int<class_int>`\ ) |const|                                    |
+-----------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`           | :ref:`is_native_menu<class_MenuBar_method_is_native_menu>`\ (\ ) |const|                                                                  |
+-----------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_disable_shortcuts<class_MenuBar_method_set_disable_shortcuts>`\ (\ disabled\: :ref:`bool<class_bool>`\ )                        |
+-----------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_menu_disabled<class_MenuBar_method_set_menu_disabled>`\ (\ menu\: :ref:`int<class_int>`, disabled\: :ref:`bool<class_bool>`\ )  |
+-----------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_menu_hidden<class_MenuBar_method_set_menu_hidden>`\ (\ menu\: :ref:`int<class_int>`, hidden\: :ref:`bool<class_bool>`\ )        |
+-----------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_menu_title<class_MenuBar_method_set_menu_title>`\ (\ menu\: :ref:`int<class_int>`, title\: :ref:`String<class_String>`\ )       |
+-----------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_menu_tooltip<class_MenuBar_method_set_menu_tooltip>`\ (\ menu\: :ref:`int<class_int>`, tooltip\: :ref:`String<class_String>`\ ) |
+-----------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
```




## Theme Properties




```text
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`       | :ref:`font_color<class_MenuBar_theme_color_font_color>`                             | ``Color(0.875, 0.875, 0.875, 1)``   |
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`       | :ref:`font_disabled_color<class_MenuBar_theme_color_font_disabled_color>`           | ``Color(0.875, 0.875, 0.875, 0.5)`` |
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`       | :ref:`font_focus_color<class_MenuBar_theme_color_font_focus_color>`                 | ``Color(0.95, 0.95, 0.95, 1)``      |
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`       | :ref:`font_hover_color<class_MenuBar_theme_color_font_hover_color>`                 | ``Color(0.95, 0.95, 0.95, 1)``      |
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`       | :ref:`font_hover_pressed_color<class_MenuBar_theme_color_font_hover_pressed_color>` | ``Color(1, 1, 1, 1)``               |
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`       | :ref:`font_outline_color<class_MenuBar_theme_color_font_outline_color>`             | ``Color(0, 0, 0, 1)``               |
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`       | :ref:`font_pressed_color<class_MenuBar_theme_color_font_pressed_color>`             | ``Color(1, 1, 1, 1)``               |
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`           | :ref:`h_separation<class_MenuBar_theme_constant_h_separation>`                      | ``4``                               |
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`           | :ref:`outline_size<class_MenuBar_theme_constant_outline_size>`                      | ``0``                               |
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Font<class_Font>`         | :ref:`font<class_MenuBar_theme_font_font>`                                          |                                     |
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`           | :ref:`font_size<class_MenuBar_theme_font_size_font_size>`                           |                                     |
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`disabled<class_MenuBar_theme_style_disabled>`                                 |                                     |
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`disabled_mirrored<class_MenuBar_theme_style_disabled_mirrored>`               |                                     |
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`hover<class_MenuBar_theme_style_hover>`                                       |                                     |
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`hover_mirrored<class_MenuBar_theme_style_hover_mirrored>`                     |                                     |
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`hover_pressed<class_MenuBar_theme_style_hover_pressed>`                       |                                     |
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`hover_pressed_mirrored<class_MenuBar_theme_style_hover_pressed_mirrored>`     |                                     |
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`normal<class_MenuBar_theme_style_normal>`                                     |                                     |
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`normal_mirrored<class_MenuBar_theme_style_normal_mirrored>`                   |                                     |
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`pressed<class_MenuBar_theme_style_pressed>`                                   |                                     |
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`pressed_mirrored<class_MenuBar_theme_style_pressed_mirrored>`                 |                                     |
+---------------------------------+-------------------------------------------------------------------------------------+-------------------------------------+
```



----



## Property Descriptions






- |void| **set_flat**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_flat**\ (\ )

Flat **MenuBar** don't display item decoration.


----





- |void| **set_language**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_language**\ (\ )

Language code used for line-breaking and text shaping algorithms. If left empty, the current locale is used instead.


----





- |void| **set_prefer_global_menu**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_prefer_global_menu**\ (\ )

If `true`, **MenuBar** will use system global menu when supported.

**Note:** If `true` and global menu is supported, this node is not displayed, has zero size, and all its child nodes except [PopupMenu](class_popupmenu.md)\ s are inaccessible.

**Note:** This property overrides the value of the [PopupMenu.prefer_native_menu](class_popupmenu.md) property of the child nodes.


----





- |void| **set_start_index**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_start_index**\ (\ )

Position order in the global menu to insert **MenuBar** items at. All menu items in the **MenuBar** are always inserted as a continuous range. Menus with lower `start_index` are inserted first. Menus with `start_index` equal to `-1` are inserted last.


----





- |void| **set_switch_on_hover**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_switch_on_hover**\ (\ )

If `true`, when the cursor hovers above menu item, it will close the current [PopupMenu](class_popupmenu.md) and open the other one.


----





- |void| **set_text_direction**\ (\ value\: [TextDirection](class_control.md)\ )
- [TextDirection](class_control.md) **get_text_direction**\ (\ )

Base text writing direction.


----



## Method Descriptions





Returns number of menu items.


----




Returns [PopupMenu](class_popupmenu.md) associated with menu item.


----




Returns menu item title.


----




Returns menu item tooltip.


----




Returns `true` if the menu item is disabled.


----




Returns `true` if the menu item is hidden.


----




Returns `true` if the current system's global menu is supported and used by this **MenuBar**.


----



|void| **set_disable_shortcuts**\ (\ disabled\: [bool](class_bool.md)\ ) `🔗`

If `true`, shortcuts are disabled and cannot be used to trigger the button.


----



|void| **set_menu_disabled**\ (\ menu\: [int](class_int.md), disabled\: [bool](class_bool.md)\ ) `🔗`

If `true`, menu item is disabled.


----



|void| **set_menu_hidden**\ (\ menu\: [int](class_int.md), hidden\: [bool](class_bool.md)\ ) `🔗`

If `true`, menu item is hidden.


----



|void| **set_menu_title**\ (\ menu\: [int](class_int.md), title\: [String](class_string.md)\ ) `🔗`

Sets menu item title.


----



|void| **set_menu_tooltip**\ (\ menu\: [int](class_int.md), tooltip\: [String](class_string.md)\ ) `🔗`

Sets menu item tooltip.


----



## Theme Property Descriptions





Default text [Color](class_color.md) of the menu item.


----




Text [Color](class_color.md) used when the menu item is disabled.


----




Text [Color](class_color.md) used when the menu item is focused. Only replaces the normal text color of the menu item. Disabled, hovered, and pressed states take precedence over this color.


----




Text [Color](class_color.md) used when the menu item is being hovered.


----




Text [Color](class_color.md) used when the menu item is being hovered and pressed.


----




The tint of text outline of the menu item.


----




Text [Color](class_color.md) used when the menu item is being pressed.


----




The horizontal space between menu items.


----




The size of the text outline.

**Note:** If using a font with [FontFile.multichannel_signed_distance_field](class_fontfile.md) enabled, its [FontFile.msdf_pixel_range](class_fontfile.md) must be set to at least *twice* the value of `outline_size` for outline rendering to look correct. Otherwise, the outline may appear to be cut off earlier than intended.


----






----




Font size of the menu item's text.


----






----






----






----






----






----






----




Default [StyleBox](class_stylebox.md) for the menu item.


----




Default [StyleBox](class_stylebox.md) for the menu item (for right-to-left layouts).


----






----

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [PopupMenu](class_popupmenu.md) · [Window](class_window.md) · [bool](class_bool.md) · [String](class_string.md) · [int](class_int.md) · [Color](class_color.md) · [Font](class_font.md) · [StyleBox](class_stylebox.md) · [FontFile](class_fontfile.md)
