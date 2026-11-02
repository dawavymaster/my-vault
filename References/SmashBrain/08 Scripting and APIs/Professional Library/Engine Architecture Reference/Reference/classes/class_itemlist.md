---
title: "Godot 4.7 - ItemList"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_itemlist.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_itemlist.rst) · [Unmodified local source](../../Source%20Files/classes/class_itemlist.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ItemList


**Inherits:** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A vertical list of selectable items with one or multiple columns.



## Description


This control provides a vertical list of selectable items that may be in a single or in multiple columns, with each item having options for text and an icon. Tooltips are supported and may be different for every item in the list.

Selectable items in the list may be selected or deselected and multiple selection may be enabled. Selection with right mouse button may also be enabled to allow use of popup context menus. Items may also be "activated" by double-clicking them or by pressing `Enter`.

Item text only supports single-line strings. Newline characters (e.g. `\n`) in the string won't produce a newline. Text wrapping is enabled in `ICON_MODE_TOP` mode, but the column's width is adjusted to fully fit its content by default. You need to set `fixed_column_width` greater than zero to wrap the text.

All `set_*` methods allow negative item indices, i.e. `-1` to access the last item, `-2` to select the second-to-last item, and so on.

**Incremental search:** Like [PopupMenu](class_popupmenu.md) and [Tree](class_tree.md), **ItemList** supports searching within the list while the control is focused. Press a key that matches the first letter of an item's name to select the first item starting with the given letter. After that point, there are two ways to perform incremental search: 1) Press the same key again before the timeout duration to select the next item starting with the same letter. 2) Press letter keys that match the rest of the word before the timeout duration to match to select the item in question directly. Both of these actions will be reset to the beginning of the list if the timeout duration has passed since the last keystroke was registered. You can adjust the timeout duration by changing [ProjectSettings.gui/timers/incremental_search_max_interval_msec](class_projectsettings.md).



## Properties




```text
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`allow_reselect<class_ItemList_property_allow_reselect>`                   | ``false``                                                                 |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`allow_rmb_select<class_ItemList_property_allow_rmb_select>`               | ``false``                                                                 |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`allow_search<class_ItemList_property_allow_search>`                       | ``true``                                                                  |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`auto_height<class_ItemList_property_auto_height>`                         | ``false``                                                                 |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`auto_width<class_ItemList_property_auto_width>`                           | ``false``                                                                 |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | clip_contents                                                                   | ``true`` (overrides :ref:`Control<class_Control_property_clip_contents>`) |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`int<class_int>`                                   | :ref:`fixed_column_width<class_ItemList_property_fixed_column_width>`           | ``0``                                                                     |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`Vector2i<class_Vector2i>`                         | :ref:`fixed_icon_size<class_ItemList_property_fixed_icon_size>`                 | ``Vector2i(0, 0)``                                                        |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`FocusMode<enum_Control_FocusMode>`                | focus_mode                                                                      | ``2`` (overrides :ref:`Control<class_Control_property_focus_mode>`)       |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`IconMode<enum_ItemList_IconMode>`                 | :ref:`icon_mode<class_ItemList_property_icon_mode>`                             | ``1``                                                                     |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`float<class_float>`                               | :ref:`icon_scale<class_ItemList_property_icon_scale>`                           | ``1.0``                                                                   |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`int<class_int>`                                   | :ref:`item_count<class_ItemList_property_item_count>`                           | ``0``                                                                     |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`item_{index}/disabled<class_ItemList_property_item_{index}/disabled>`     | ``false``                                                                 |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>`                       | :ref:`item_{index}/icon<class_ItemList_property_item_{index}/icon>`             |                                                                           |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`item_{index}/selectable<class_ItemList_property_item_{index}/selectable>` | ``true``                                                                  |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`String<class_String>`                             | :ref:`item_{index}/text<class_ItemList_property_item_{index}/text>`             | ``""``                                                                    |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`int<class_int>`                                   | :ref:`max_columns<class_ItemList_property_max_columns>`                         | ``1``                                                                     |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`int<class_int>`                                   | :ref:`max_text_lines<class_ItemList_property_max_text_lines>`                   | ``1``                                                                     |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`same_column_width<class_ItemList_property_same_column_width>`             | ``false``                                                                 |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`ScrollHintMode<enum_ItemList_ScrollHintMode>`     | :ref:`scroll_hint_mode<class_ItemList_property_scroll_hint_mode>`               | ``0``                                                                     |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`SelectMode<enum_ItemList_SelectMode>`             | :ref:`select_mode<class_ItemList_property_select_mode>`                         | ``0``                                                                     |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`OverrunBehavior<enum_TextServer_OverrunBehavior>` | :ref:`text_overrun_behavior<class_ItemList_property_text_overrun_behavior>`     | ``3``                                                                     |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`tile_scroll_hint<class_ItemList_property_tile_scroll_hint>`               | ``false``                                                                 |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`wraparound_items<class_ItemList_property_wraparound_items>`               | ``true``                                                                  |
+---------------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
```




## Methods




```text
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                 | :ref:`add_icon_item<class_ItemList_method_add_icon_item>`\ (\ icon\: :ref:`Texture2D<class_Texture2D>`, selectable\: :ref:`bool<class_bool>` = true\ )                                   |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                 | :ref:`add_item<class_ItemList_method_add_item>`\ (\ text\: :ref:`String<class_String>`, icon\: :ref:`Texture2D<class_Texture2D>` = null, selectable\: :ref:`bool<class_bool>` = true\ )  |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`center_on_current<class_ItemList_method_center_on_current>`\ (\ center_verically\: :ref:`bool<class_bool>` = true, center_horizontally\: :ref:`bool<class_bool>` = true\ )         |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`clear<class_ItemList_method_clear>`\ (\ )                                                                                                                                          |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`deselect<class_ItemList_method_deselect>`\ (\ idx\: :ref:`int<class_int>`\ )                                                                                                       |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`deselect_all<class_ItemList_method_deselect_all>`\ (\ )                                                                                                                            |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`ensure_current_is_visible<class_ItemList_method_ensure_current_is_visible>`\ (\ )                                                                                                  |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`force_update_list_size<class_ItemList_method_force_update_list_size>`\ (\ )                                                                                                        |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`HScrollBar<class_HScrollBar>`                   | :ref:`get_h_scroll_bar<class_ItemList_method_get_h_scroll_bar>`\ (\ )                                                                                                                    |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                 | :ref:`get_item_at_position<class_ItemList_method_get_item_at_position>`\ (\ position\: :ref:`Vector2<class_Vector2>`, exact\: :ref:`bool<class_bool>` = false\ ) |const|                 |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AutoTranslateMode<enum_Node_AutoTranslateMode>` | :ref:`get_item_auto_translate_mode<class_ItemList_method_get_item_auto_translate_mode>`\ (\ idx\: :ref:`int<class_int>`\ ) |const|                                                       |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Color<class_Color>`                             | :ref:`get_item_custom_bg_color<class_ItemList_method_get_item_custom_bg_color>`\ (\ idx\: :ref:`int<class_int>`\ ) |const|                                                               |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Color<class_Color>`                             | :ref:`get_item_custom_fg_color<class_ItemList_method_get_item_custom_fg_color>`\ (\ idx\: :ref:`int<class_int>`\ ) |const|                                                               |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>`                     | :ref:`get_item_icon<class_ItemList_method_get_item_icon>`\ (\ idx\: :ref:`int<class_int>`\ ) |const|                                                                                     |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Color<class_Color>`                             | :ref:`get_item_icon_modulate<class_ItemList_method_get_item_icon_modulate>`\ (\ idx\: :ref:`int<class_int>`\ ) |const|                                                                   |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Rect2<class_Rect2>`                             | :ref:`get_item_icon_region<class_ItemList_method_get_item_icon_region>`\ (\ idx\: :ref:`int<class_int>`\ ) |const|                                                                       |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                           | :ref:`get_item_language<class_ItemList_method_get_item_language>`\ (\ idx\: :ref:`int<class_int>`\ ) |const|                                                                             |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`                         | :ref:`get_item_metadata<class_ItemList_method_get_item_metadata>`\ (\ idx\: :ref:`int<class_int>`\ ) |const|                                                                             |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Rect2<class_Rect2>`                             | :ref:`get_item_rect<class_ItemList_method_get_item_rect>`\ (\ idx\: :ref:`int<class_int>`, expand\: :ref:`bool<class_bool>` = true\ ) |const|                                            |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                           | :ref:`get_item_text<class_ItemList_method_get_item_text>`\ (\ idx\: :ref:`int<class_int>`\ ) |const|                                                                                     |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TextDirection<enum_Control_TextDirection>`      | :ref:`get_item_text_direction<class_ItemList_method_get_item_text_direction>`\ (\ idx\: :ref:`int<class_int>`\ ) |const|                                                                 |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                           | :ref:`get_item_tooltip<class_ItemList_method_get_item_tooltip>`\ (\ idx\: :ref:`int<class_int>`\ ) |const|                                                                               |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedInt32Array<class_PackedInt32Array>`       | :ref:`get_selected_items<class_ItemList_method_get_selected_items>`\ (\ )                                                                                                                |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`VScrollBar<class_VScrollBar>`                   | :ref:`get_v_scroll_bar<class_ItemList_method_get_v_scroll_bar>`\ (\ )                                                                                                                    |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                               | :ref:`is_anything_selected<class_ItemList_method_is_anything_selected>`\ (\ )                                                                                                            |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                               | :ref:`is_item_disabled<class_ItemList_method_is_item_disabled>`\ (\ idx\: :ref:`int<class_int>`\ ) |const|                                                                               |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                               | :ref:`is_item_icon_transposed<class_ItemList_method_is_item_icon_transposed>`\ (\ idx\: :ref:`int<class_int>`\ ) |const|                                                                 |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                               | :ref:`is_item_selectable<class_ItemList_method_is_item_selectable>`\ (\ idx\: :ref:`int<class_int>`\ ) |const|                                                                           |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                               | :ref:`is_item_tooltip_enabled<class_ItemList_method_is_item_tooltip_enabled>`\ (\ idx\: :ref:`int<class_int>`\ ) |const|                                                                 |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                               | :ref:`is_selected<class_ItemList_method_is_selected>`\ (\ idx\: :ref:`int<class_int>`\ ) |const|                                                                                         |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`move_item<class_ItemList_method_move_item>`\ (\ from_idx\: :ref:`int<class_int>`, to_idx\: :ref:`int<class_int>`\ )                                                                |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`remove_item<class_ItemList_method_remove_item>`\ (\ idx\: :ref:`int<class_int>`\ )                                                                                                 |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`select<class_ItemList_method_select>`\ (\ idx\: :ref:`int<class_int>`, single\: :ref:`bool<class_bool>` = true\ )                                                                  |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_item_auto_translate_mode<class_ItemList_method_set_item_auto_translate_mode>`\ (\ idx\: :ref:`int<class_int>`, mode\: :ref:`AutoTranslateMode<enum_Node_AutoTranslateMode>`\ ) |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_item_custom_bg_color<class_ItemList_method_set_item_custom_bg_color>`\ (\ idx\: :ref:`int<class_int>`, custom_bg_color\: :ref:`Color<class_Color>`\ )                          |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_item_custom_fg_color<class_ItemList_method_set_item_custom_fg_color>`\ (\ idx\: :ref:`int<class_int>`, custom_fg_color\: :ref:`Color<class_Color>`\ )                          |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_item_disabled<class_ItemList_method_set_item_disabled>`\ (\ idx\: :ref:`int<class_int>`, disabled\: :ref:`bool<class_bool>`\ )                                                 |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_item_icon<class_ItemList_method_set_item_icon>`\ (\ idx\: :ref:`int<class_int>`, icon\: :ref:`Texture2D<class_Texture2D>`\ )                                                   |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_item_icon_modulate<class_ItemList_method_set_item_icon_modulate>`\ (\ idx\: :ref:`int<class_int>`, modulate\: :ref:`Color<class_Color>`\ )                                     |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_item_icon_region<class_ItemList_method_set_item_icon_region>`\ (\ idx\: :ref:`int<class_int>`, rect\: :ref:`Rect2<class_Rect2>`\ )                                             |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_item_icon_transposed<class_ItemList_method_set_item_icon_transposed>`\ (\ idx\: :ref:`int<class_int>`, transposed\: :ref:`bool<class_bool>`\ )                                 |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_item_language<class_ItemList_method_set_item_language>`\ (\ idx\: :ref:`int<class_int>`, language\: :ref:`String<class_String>`\ )                                             |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_item_metadata<class_ItemList_method_set_item_metadata>`\ (\ idx\: :ref:`int<class_int>`, metadata\: :ref:`Variant<class_Variant>`\ )                                           |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_item_selectable<class_ItemList_method_set_item_selectable>`\ (\ idx\: :ref:`int<class_int>`, selectable\: :ref:`bool<class_bool>`\ )                                           |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_item_text<class_ItemList_method_set_item_text>`\ (\ idx\: :ref:`int<class_int>`, text\: :ref:`String<class_String>`\ )                                                         |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_item_text_direction<class_ItemList_method_set_item_text_direction>`\ (\ idx\: :ref:`int<class_int>`, direction\: :ref:`TextDirection<enum_Control_TextDirection>`\ )           |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_item_tooltip<class_ItemList_method_set_item_tooltip>`\ (\ idx\: :ref:`int<class_int>`, tooltip\: :ref:`String<class_String>`\ )                                                |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`set_item_tooltip_enabled<class_ItemList_method_set_item_tooltip_enabled>`\ (\ idx\: :ref:`int<class_int>`, enable\: :ref:`bool<class_bool>`\ )                                     |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                | :ref:`sort_items_by_text<class_ItemList_method_sort_items_by_text>`\ (\ )                                                                                                                |
+-------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```




## Theme Properties




```text
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_color<class_ItemList_theme_color_font_color>`                                   | ``Color(0.65, 0.65, 0.65, 1)`` |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_hovered_color<class_ItemList_theme_color_font_hovered_color>`                   | ``Color(0.95, 0.95, 0.95, 1)`` |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_hovered_selected_color<class_ItemList_theme_color_font_hovered_selected_color>` | ``Color(1, 1, 1, 1)``          |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_outline_color<class_ItemList_theme_color_font_outline_color>`                   | ``Color(0, 0, 0, 1)``          |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_selected_color<class_ItemList_theme_color_font_selected_color>`                 | ``Color(1, 1, 1, 1)``          |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`Color<class_Color>`         | :ref:`guide_color<class_ItemList_theme_color_guide_color>`                                 | ``Color(0.7, 0.7, 0.7, 0.25)`` |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`Color<class_Color>`         | :ref:`scroll_hint_color<class_ItemList_theme_color_scroll_hint_color>`                     | ``Color(0, 0, 0, 1)``          |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`int<class_int>`             | :ref:`h_separation<class_ItemList_theme_constant_h_separation>`                            | ``4``                          |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`int<class_int>`             | :ref:`icon_margin<class_ItemList_theme_constant_icon_margin>`                              | ``4``                          |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`int<class_int>`             | :ref:`line_separation<class_ItemList_theme_constant_line_separation>`                      | ``2``                          |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`int<class_int>`             | :ref:`outline_size<class_ItemList_theme_constant_outline_size>`                            | ``0``                          |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`int<class_int>`             | :ref:`v_separation<class_ItemList_theme_constant_v_separation>`                            | ``4``                          |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`Font<class_Font>`           | :ref:`font<class_ItemList_theme_font_font>`                                                |                                |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`int<class_int>`             | :ref:`font_size<class_ItemList_theme_font_size_font_size>`                                 |                                |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`scroll_hint<class_ItemList_theme_icon_scroll_hint>`                                  |                                |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`cursor<class_ItemList_theme_style_cursor>`                                           |                                |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`cursor_unfocused<class_ItemList_theme_style_cursor_unfocused>`                       |                                |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`focus<class_ItemList_theme_style_focus>`                                             |                                |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`hovered<class_ItemList_theme_style_hovered>`                                         |                                |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`hovered_selected<class_ItemList_theme_style_hovered_selected>`                       |                                |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`hovered_selected_focus<class_ItemList_theme_style_hovered_selected_focus>`           |                                |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`panel<class_ItemList_theme_style_panel>`                                             |                                |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`selected<class_ItemList_theme_style_selected>`                                       |                                |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`selected_focus<class_ItemList_theme_style_selected_focus>`                           |                                |
+-----------------------------------+--------------------------------------------------------------------------------------------+--------------------------------+
```



----



## Signals




**empty_clicked**\ (\ at_position\: [Vector2](class_vector2.md), mouse_button_index\: [int](class_int.md)\ ) `🔗`

Emitted when any mouse click is issued within the rect of the list but on empty space.

\ `at_position` is the click position in this control's local coordinate system.


----



**item_activated**\ (\ index\: [int](class_int.md)\ ) `🔗`

Emitted when specified list item is activated via double-clicking or by pressing `Enter`.


----



**item_clicked**\ (\ index\: [int](class_int.md), at_position\: [Vector2](class_vector2.md), mouse_button_index\: [int](class_int.md)\ ) `🔗`

Emitted when specified list item has been clicked with any mouse button.

\ `at_position` is the click position in this control's local coordinate system.


----



**item_selected**\ (\ index\: [int](class_int.md)\ ) `🔗`

Emitted when specified item has been selected. Only applicable in single selection mode.

\ `allow_reselect` must be enabled to reselect an item.


----



**multi_selected**\ (\ index\: [int](class_int.md), selected\: [bool](class_bool.md)\ ) `🔗`

Emitted when a multiple selection is altered on a list allowing multiple selection.


----



## Enumerations




enum **IconMode**: `🔗`




Icon is drawn above the text.




Icon is drawn to the left of the text.


----



enum **SelectMode**: `🔗`




Only allow selecting a single item.




Allows selecting multiple items by holding `Ctrl` or `Shift`.




Allows selecting multiple items by toggling them on and off.


----



enum **ScrollHintMode**: `🔗`




Scroll hints will never be shown.




Scroll hints will be shown at the top and bottom.




Only the top scroll hint will be shown.




Only the bottom scroll hint will be shown.


----



## Property Descriptions






- |void| **set_allow_reselect**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_allow_reselect**\ (\ )

If `true`, the currently selected item can be selected again.


----





- |void| **set_allow_rmb_select**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_allow_rmb_select**\ (\ )

If `true`, right mouse button click can select items.


----





- |void| **set_allow_search**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_allow_search**\ (\ )

If `true`, allows navigating the **ItemList** with letter keys through incremental search.


----





- |void| **set_auto_height**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **has_auto_height**\ (\ )

If `true`, the control will automatically resize the height to fit its content.


----





- |void| **set_auto_width**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **has_auto_width**\ (\ )

If `true`, the control will automatically resize the width to fit its content.


----





- |void| **set_fixed_column_width**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_fixed_column_width**\ (\ )

The width all columns will be adjusted to.

A value of zero disables the adjustment, each item will have a width equal to the width of its content and the columns will have an uneven width.


----





- |void| **set_fixed_icon_size**\ (\ value\: [Vector2i](class_vector2i.md)\ )
- [Vector2i](class_vector2i.md) **get_fixed_icon_size**\ (\ )

The size all icons will be adjusted to.

If either X or Y component is not greater than zero, icon size won't be affected.


----





- |void| **set_icon_mode**\ (\ value\: `IconMode`\ )
- `IconMode` **get_icon_mode**\ (\ )

The icon position, whether above or to the left of the text. See the `IconMode` constants.


----





- |void| **set_icon_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_icon_scale**\ (\ )

The scale of icon applied after `fixed_icon_size` and transposing takes effect.


----





- |void| **set_item_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_item_count**\ (\ )

The number of items currently in the list.


----




If `true`, the item at `index` is disabled.

**Note:** `index` is a value in the `0 .. item_count - 1` range.


----




The icon of the item at `index`.

**Note:** `index` is a value in the `0 .. item_count - 1` range.


----




If `true`, the item at `index` is selectable.

**Note:** `index` is a value in the `0 .. item_count - 1` range.


----




The text of the item at `index`.

**Note:** `index` is a value in the `0 .. item_count - 1` range.


----





- |void| **set_max_columns**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_max_columns**\ (\ )

Maximum columns the list will have.

If greater than zero, the content will be split among the specified columns.

A value of zero means unlimited columns, i.e. all items will be put in the same row.


----





- |void| **set_max_text_lines**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_max_text_lines**\ (\ )

Maximum lines of text allowed in each item. Space will be reserved even when there is not enough lines of text to display.

**Note:** This property takes effect only when `icon_mode` is `ICON_MODE_TOP`. To make the text wrap, `fixed_column_width` should be greater than zero.


----





- |void| **set_same_column_width**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_same_column_width**\ (\ )

Whether all columns will have the same width.

If `true`, the width is equal to the largest column width of all columns.


----





- |void| **set_scroll_hint_mode**\ (\ value\: `ScrollHintMode`\ )
- `ScrollHintMode` **get_scroll_hint_mode**\ (\ )

The way which scroll hints (indicators that show that the content can still be scrolled in a certain direction) will be shown.


----





- |void| **set_select_mode**\ (\ value\: `SelectMode`\ )
- `SelectMode` **get_select_mode**\ (\ )

Allows single or multiple item selection. See the `SelectMode` constants.


----





- |void| **set_text_overrun_behavior**\ (\ value\: [OverrunBehavior](class_textserver.md)\ )
- [OverrunBehavior](class_textserver.md) **get_text_overrun_behavior**\ (\ )

The clipping behavior when the text exceeds an item's bounding rectangle.


----





- |void| **set_tile_scroll_hint**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_scroll_hint_tiled**\ (\ )

If `true`, the scroll hint texture will be tiled instead of stretched. See `scroll_hint_mode`.


----





- |void| **set_wraparound_items**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **has_wraparound_items**\ (\ )

If `true`, the control will automatically move items into a new row to fit its content. See also [HFlowContainer](https://docs.godotengine.org/en/4.7/classes/class_hflowcontainer.html) for this behavior.

If `false`, the control will add a horizontal scrollbar to make all items visible.


----



## Method Descriptions





Adds an item to the item list with no text, only an icon. Returns the index of an added item.


----




Adds an item to the item list with specified text. Returns the index of an added item.

Specify an `icon`, or use `null` as the `icon` for a list item with no icon.

If `selectable` is `true`, the list item will be selectable.


----



|void| **center_on_current**\ (\ center_verically\: [bool](class_bool.md) = true, center_horizontally\: [bool](class_bool.md) = true\ ) `🔗`

Ensures the currently selected item (the first selected item if multiple selection is enabled) is visible, adjusting the scroll position as necessary to place the item at the center of the list if possible. See also `ensure_current_is_visible()`.

Fails and prints an error if both arguments are `false`.


----



|void| **clear**\ (\ ) `🔗`

Removes all items from the list.


----



|void| **deselect**\ (\ idx\: [int](class_int.md)\ ) `🔗`

Ensures the item associated with the specified index is not selected.


----



|void| **deselect_all**\ (\ ) `🔗`

Ensures there are no items selected.


----



|void| **ensure_current_is_visible**\ (\ ) `🔗`

Ensures the currently selected item (the first selected item if multiple selection is enabled) is visible, adjusting the scroll position as necessary. See also `center_on_current()`.


----



|void| **force_update_list_size**\ (\ ) `🔗`

Forces an update to the list size based on its items. This happens automatically whenever size of the items, or other relevant settings like `auto_height`, change. The method can be used to trigger the update ahead of next drawing pass.


----




Returns the horizontal scrollbar.

**Warning:** This is a required internal node, removing and freeing it may cause a crash. If you wish to hide it or any of its children, use their [CanvasItem.visible](class_canvasitem.md) property.


----




Returns the item index at the given `position`.

When there is no item at that point, -1 will be returned if `exact` is `true`, and the closest item index will be returned otherwise.

**Note:** The returned value is unreliable if called right after modifying the **ItemList**, before it redraws in the next frame.


----




Returns item's auto translate mode.


----




Returns the custom background color of the item specified by `idx` index.


----




Returns the custom foreground color of the item specified by `idx` index.


----




Returns the icon associated with the specified index.


----




Returns a [Color](class_color.md) modulating item's icon at the specified index.


----




Returns the region of item's icon used. The whole icon will be used if the region has no area.


----




Returns item's text language code.


----




Returns the metadata value of the specified index.


----




Returns the position and size of the item with the specified index, in the coordinate system of the **ItemList** node. If `expand` is `true` the last column expands to fill the rest of the row.

**Note:** The returned value is unreliable if called right after modifying the **ItemList**, before it redraws in the next frame.


----




Returns the text associated with the specified index.


----




Returns item's text base writing direction.


----




Returns the tooltip hint associated with the specified index.


----




Returns an array with the indexes of the selected items.


----




Returns the vertical scrollbar.

**Warning:** This is a required internal node, removing and freeing it may cause a crash. If you wish to hide it or any of its children, use their [CanvasItem.visible](class_canvasitem.md) property.


----




Returns `true` if one or more items are selected.


----




Returns `true` if the item at the specified index is disabled.


----




Returns `true` if the item icon will be drawn transposed, i.e. the X and Y axes are swapped.


----




Returns `true` if the item at the specified index is selectable.


----




Returns `true` if the tooltip is enabled for specified item index.


----




Returns `true` if the item at the specified index is currently selected.


----



|void| **move_item**\ (\ from_idx\: [int](class_int.md), to_idx\: [int](class_int.md)\ ) `🔗`

Moves item from index `from_idx` to `to_idx`.


----



|void| **remove_item**\ (\ idx\: [int](class_int.md)\ ) `🔗`

Removes the item specified by `idx` index from the list.


----



|void| **select**\ (\ idx\: [int](class_int.md), single\: [bool](class_bool.md) = true\ ) `🔗`

Selects the item at the specified index.

**Note:** This method does not trigger the item selection signal.


----



|void| **set_item_auto_translate_mode**\ (\ idx\: [int](class_int.md), mode\: [AutoTranslateMode](class_node.md)\ ) `🔗`

Sets the auto translate mode of the item associated with the specified index.

Items use [Node.AUTO_TRANSLATE_MODE_INHERIT](class_node.md) by default, which uses the same auto translate mode as the **ItemList** itself.


----



|void| **set_item_custom_bg_color**\ (\ idx\: [int](class_int.md), custom_bg_color\: [Color](class_color.md)\ ) `🔗`

Sets the background color of the item specified by `idx` index to the specified [Color](class_color.md).


----



|void| **set_item_custom_fg_color**\ (\ idx\: [int](class_int.md), custom_fg_color\: [Color](class_color.md)\ ) `🔗`

Sets the foreground color of the item specified by `idx` index to the specified [Color](class_color.md).


----



|void| **set_item_disabled**\ (\ idx\: [int](class_int.md), disabled\: [bool](class_bool.md)\ ) `🔗`

Disables (or enables) the item at the specified index.

Disabled items cannot be selected and do not trigger activation signals (when double-clicking or pressing `Enter`).


----



|void| **set_item_icon**\ (\ idx\: [int](class_int.md), icon\: [Texture2D](class_texture2d.md)\ ) `🔗`

Sets (or replaces) the icon's [Texture2D](class_texture2d.md) associated with the specified index.


----



|void| **set_item_icon_modulate**\ (\ idx\: [int](class_int.md), modulate\: [Color](class_color.md)\ ) `🔗`

Sets a modulating [Color](class_color.md) of the item associated with the specified index.


----



|void| **set_item_icon_region**\ (\ idx\: [int](class_int.md), rect\: [Rect2](class_rect2.md)\ ) `🔗`

Sets the region of item's icon used. The whole icon will be used if the region has no area.


----



|void| **set_item_icon_transposed**\ (\ idx\: [int](class_int.md), transposed\: [bool](class_bool.md)\ ) `🔗`

Sets whether the item icon will be drawn transposed.


----



|void| **set_item_language**\ (\ idx\: [int](class_int.md), language\: [String](class_string.md)\ ) `🔗`

Sets the language code of the text for the item at the given index to `language`. This is used for line-breaking and text shaping algorithms. If `language` is empty, the current locale is used.


----



|void| **set_item_metadata**\ (\ idx\: [int](class_int.md), metadata\: [Variant](class_variant.md)\ ) `🔗`

Sets a value (of any type) to be stored with the item associated with the specified index.


----



|void| **set_item_selectable**\ (\ idx\: [int](class_int.md), selectable\: [bool](class_bool.md)\ ) `🔗`

Allows or disallows selection of the item associated with the specified index.


----



|void| **set_item_text**\ (\ idx\: [int](class_int.md), text\: [String](class_string.md)\ ) `🔗`

Sets text of the item associated with the specified index.


----



|void| **set_item_text_direction**\ (\ idx\: [int](class_int.md), direction\: [TextDirection](class_control.md)\ ) `🔗`

Sets item's text base writing direction.


----



|void| **set_item_tooltip**\ (\ idx\: [int](class_int.md), tooltip\: [String](class_string.md)\ ) `🔗`

Sets the tooltip hint for the item associated with the specified index.


----



|void| **set_item_tooltip_enabled**\ (\ idx\: [int](class_int.md), enable\: [bool](class_bool.md)\ ) `🔗`

Sets whether the tooltip hint is enabled for specified item index.


----



|void| **sort_items_by_text**\ (\ ) `🔗`

Sorts items in the list by their text.


----



## Theme Property Descriptions





Default text [Color](class_color.md) of the item.


----




Text [Color](class_color.md) used when the item is hovered and not selected yet.


----




Text [Color](class_color.md) used when the item is hovered and selected.


----




The tint of text outline of the item.


----




Text [Color](class_color.md) used when the item is selected, but not hovered.


----






----






----




The horizontal spacing between items.


----




The spacing between item's icon and text.


----




The vertical spacing between each line of text.


----




The size of the item text outline.

**Note:** If using a font with [FontFile.multichannel_signed_distance_field](class_fontfile.md) enabled, its [FontFile.msdf_pixel_range](class_fontfile.md) must be set to at least *twice* the value of `outline_size` for outline rendering to look correct. Otherwise, the outline may appear to be cut off earlier than intended.


----




The vertical spacing between items.


----






----




Font size of the item's text.


----




The indicator that will be shown when the content can still be scrolled. See `scroll_hint_mode`.


----






----






----




The focused style for the **ItemList**, drawn on top of everything.


----






----






----






----




The background style for the **ItemList**.


----






----

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [PopupMenu](class_popupmenu.md) · [Tree](class_tree.md) · [ProjectSettings](class_projectsettings.md) · [bool](class_bool.md) · [int](class_int.md) · [Vector2i](class_vector2i.md) · [float](class_float.md) · [Texture2D](class_texture2d.md) · [String](class_string.md) · [TextServer](class_textserver.md) · [Vector2](class_vector2.md) · [Color](class_color.md) · [Rect2](class_rect2.md) · [Variant](class_variant.md) · [PackedInt32Array](class_packedint32array.md) · [Font](class_font.md) · [StyleBox](class_stylebox.md) · [FontFile](class_fontfile.md)
