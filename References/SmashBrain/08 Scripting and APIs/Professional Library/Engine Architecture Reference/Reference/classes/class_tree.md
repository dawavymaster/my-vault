---
title: "Godot 4.7 - Tree"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_tree.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_tree.rst) · [Unmodified local source](../../Source%20Files/classes/class_tree.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Tree


**Inherits:** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A control used to show a set of internal [TreeItem](class_treeitem.md)\ s in a hierarchical structure.



## Description


A control used to show a set of internal [TreeItem](class_treeitem.md)\ s in a hierarchical structure. The tree items can be selected, expanded and collapsed. The tree can have multiple columns with custom controls like [LineEdit](class_lineedit.md)\ s, buttons and popups. It can be useful for structured displays and interactions.

Trees are built via code, using [TreeItem](class_treeitem.md) objects to create the structure. They have a single root, but multiple roots can be simulated with `hide_root`:




```gdscript
func _ready():
    var tree = Tree.new()
    var root = tree.create_item()
    tree.hide_root = true
    var child1 = tree.create_item(root)
    var child2 = tree.create_item(root)
    var subchild1 = tree.create_item(child1)
    subchild1.set_text(0, "Subchild1")
```


```csharp
public override void _Ready()
{
    var tree = new Tree();
    TreeItem root = tree.CreateItem();
    tree.HideRoot = true;
    TreeItem child1 = tree.CreateItem(root);
    TreeItem child2 = tree.CreateItem(root);
    TreeItem subchild1 = tree.CreateItem(child1);
    subchild1.SetText(0, "Subchild1");
}
```

To iterate over all the [TreeItem](class_treeitem.md) objects in a **Tree** object, use [TreeItem.get_next()](class_treeitem.md) and [TreeItem.get_first_child()](class_treeitem.md) after getting the root through `get_root()`. You can use [Object.free()](class_object.md) on a [TreeItem](class_treeitem.md) to remove it from the **Tree**.

**Incremental search:** Like [ItemList](class_itemlist.md) and [PopupMenu](class_popupmenu.md), **Tree** supports searching within the list while the control is focused. Press a key that matches the first letter of an item's name to select the first item starting with the given letter. After that point, there are two ways to perform incremental search: 1) Press the same key again before the timeout duration to select the next item starting with the same letter. 2) Press letter keys that match the rest of the word before the timeout duration to match to select the item in question directly. Both of these actions will be reset to the beginning of the list if the timeout duration has passed since the last keystroke was registered. You can adjust the timeout duration by changing [ProjectSettings.gui/timers/incremental_search_max_interval_msec](class_projectsettings.md).



## Properties




```text
+-------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                         | :ref:`allow_reselect<class_Tree_property_allow_reselect>`                       | ``false``                                                                 |
+-------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                         | :ref:`allow_rmb_select<class_Tree_property_allow_rmb_select>`                   | ``false``                                                                 |
+-------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                         | :ref:`allow_search<class_Tree_property_allow_search>`                           | ``true``                                                                  |
+-------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                         | :ref:`auto_tooltip<class_Tree_property_auto_tooltip>`                           | ``true``                                                                  |
+-------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                         | clip_contents                                                                   | ``true`` (overrides :ref:`Control<class_Control_property_clip_contents>`) |
+-------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                         | :ref:`column_titles_visible<class_Tree_property_column_titles_visible>`         | ``false``                                                                 |
+-------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`int<class_int>`                           | :ref:`columns<class_Tree_property_columns>`                                     | ``1``                                                                     |
+-------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`int<class_int>`                           | :ref:`drop_mode_flags<class_Tree_property_drop_mode_flags>`                     | ``0``                                                                     |
+-------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                         | :ref:`enable_drag_unfolding<class_Tree_property_enable_drag_unfolding>`         | ``true``                                                                  |
+-------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                         | :ref:`enable_recursive_folding<class_Tree_property_enable_recursive_folding>`   | ``true``                                                                  |
+-------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`FocusMode<enum_Control_FocusMode>`        | focus_mode                                                                      | ``2`` (overrides :ref:`Control<class_Control_property_focus_mode>`)       |
+-------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                         | :ref:`hide_folding<class_Tree_property_hide_folding>`                           | ``false``                                                                 |
+-------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                         | :ref:`hide_root<class_Tree_property_hide_root>`                                 | ``false``                                                                 |
+-------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`ScrollHintMode<enum_Tree_ScrollHintMode>` | :ref:`scroll_hint_mode<class_Tree_property_scroll_hint_mode>`                   | ``0``                                                                     |
+-------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                         | :ref:`scroll_horizontal_enabled<class_Tree_property_scroll_horizontal_enabled>` | ``true``                                                                  |
+-------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                         | :ref:`scroll_vertical_enabled<class_Tree_property_scroll_vertical_enabled>`     | ``true``                                                                  |
+-------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`SelectMode<enum_Tree_SelectMode>`         | :ref:`select_mode<class_Tree_property_select_mode>`                             | ``0``                                                                     |
+-------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                         | :ref:`tile_scroll_hint<class_Tree_property_tile_scroll_hint>`                   | ``false``                                                                 |
+-------------------------------------------------+---------------------------------------------------------------------------------+---------------------------------------------------------------------------+
```




## Methods




```text
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                            | :ref:`clear<class_Tree_method_clear>`\ (\ )                                                                                                                                                                |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TreeItem<class_TreeItem>`                                   | :ref:`create_item<class_Tree_method_create_item>`\ (\ parent\: :ref:`TreeItem<class_TreeItem>` = null, index\: :ref:`int<class_int>` = -1\ )                                                               |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                            | :ref:`deselect_all<class_Tree_method_deselect_all>`\ (\ )                                                                                                                                                  |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                           | :ref:`edit_selected<class_Tree_method_edit_selected>`\ (\ force_edit\: :ref:`bool<class_bool>` = false\ )                                                                                                  |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                            | :ref:`ensure_cursor_is_visible<class_Tree_method_ensure_cursor_is_visible>`\ (\ )                                                                                                                          |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                             | :ref:`get_button_id_at_position<class_Tree_method_get_button_id_at_position>`\ (\ position\: :ref:`Vector2<class_Vector2>`\ ) |const|                                                                      |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                             | :ref:`get_column_at_position<class_Tree_method_get_column_at_position>`\ (\ position\: :ref:`Vector2<class_Vector2>`\ ) |const|                                                                            |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                             | :ref:`get_column_expand_ratio<class_Tree_method_get_column_expand_ratio>`\ (\ column\: :ref:`int<class_int>`\ ) |const|                                                                                    |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                       | :ref:`get_column_title<class_Tree_method_get_column_title>`\ (\ column\: :ref:`int<class_int>`\ ) |const|                                                                                                  |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`HorizontalAlignment<enum_@GlobalScope_HorizontalAlignment>` | :ref:`get_column_title_alignment<class_Tree_method_get_column_title_alignment>`\ (\ column\: :ref:`int<class_int>`\ ) |const|                                                                              |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TextDirection<enum_Control_TextDirection>`                  | :ref:`get_column_title_direction<class_Tree_method_get_column_title_direction>`\ (\ column\: :ref:`int<class_int>`\ ) |const|                                                                              |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                       | :ref:`get_column_title_language<class_Tree_method_get_column_title_language>`\ (\ column\: :ref:`int<class_int>`\ ) |const|                                                                                |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                                       | :ref:`get_column_title_tooltip_text<class_Tree_method_get_column_title_tooltip_text>`\ (\ column\: :ref:`int<class_int>`\ ) |const|                                                                        |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                             | :ref:`get_column_width<class_Tree_method_get_column_width>`\ (\ column\: :ref:`int<class_int>`\ ) |const|                                                                                                  |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`                                             | :ref:`get_custom_drawing_canvas_item<class_Tree_method_get_custom_drawing_canvas_item>`\ (\ ) |const|                                                                                                      |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Rect2<class_Rect2>`                                         | :ref:`get_custom_popup_rect<class_Tree_method_get_custom_popup_rect>`\ (\ ) |const|                                                                                                                        |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                             | :ref:`get_drop_section_at_position<class_Tree_method_get_drop_section_at_position>`\ (\ position\: :ref:`Vector2<class_Vector2>`\ ) |const|                                                                |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TreeItem<class_TreeItem>`                                   | :ref:`get_edited<class_Tree_method_get_edited>`\ (\ ) |const|                                                                                                                                              |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                             | :ref:`get_edited_column<class_Tree_method_get_edited_column>`\ (\ ) |const|                                                                                                                                |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Rect2<class_Rect2>`                                         | :ref:`get_item_area_rect<class_Tree_method_get_item_area_rect>`\ (\ item\: :ref:`TreeItem<class_TreeItem>`, column\: :ref:`int<class_int>` = -1, button_index\: :ref:`int<class_int>` = -1\ ) |const|      |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TreeItem<class_TreeItem>`                                   | :ref:`get_item_at_position<class_Tree_method_get_item_at_position>`\ (\ position\: :ref:`Vector2<class_Vector2>`\ ) |const|                                                                                |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TreeItem<class_TreeItem>`                                   | :ref:`get_next_selected<class_Tree_method_get_next_selected>`\ (\ from\: :ref:`TreeItem<class_TreeItem>`\ )                                                                                                |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                             | :ref:`get_pressed_button<class_Tree_method_get_pressed_button>`\ (\ ) |const|                                                                                                                              |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TreeItem<class_TreeItem>`                                   | :ref:`get_root<class_Tree_method_get_root>`\ (\ ) |const|                                                                                                                                                  |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                                     | :ref:`get_scroll<class_Tree_method_get_scroll>`\ (\ ) |const|                                                                                                                                              |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TreeItem<class_TreeItem>`                                   | :ref:`get_selected<class_Tree_method_get_selected>`\ (\ ) |const|                                                                                                                                          |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                             | :ref:`get_selected_column<class_Tree_method_get_selected_column>`\ (\ ) |const|                                                                                                                            |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                           | :ref:`is_column_clipping_content<class_Tree_method_is_column_clipping_content>`\ (\ column\: :ref:`int<class_int>`\ ) |const|                                                                              |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                           | :ref:`is_column_expanding<class_Tree_method_is_column_expanding>`\ (\ column\: :ref:`int<class_int>`\ ) |const|                                                                                            |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                            | :ref:`scroll_to_item<class_Tree_method_scroll_to_item>`\ (\ item\: :ref:`TreeItem<class_TreeItem>`, center_on_item\: :ref:`bool<class_bool>` = false\ )                                                    |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                            | :ref:`set_column_clip_content<class_Tree_method_set_column_clip_content>`\ (\ column\: :ref:`int<class_int>`, enable\: :ref:`bool<class_bool>`\ )                                                          |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                            | :ref:`set_column_custom_minimum_width<class_Tree_method_set_column_custom_minimum_width>`\ (\ column\: :ref:`int<class_int>`, min_width\: :ref:`int<class_int>`\ )                                         |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                            | :ref:`set_column_expand<class_Tree_method_set_column_expand>`\ (\ column\: :ref:`int<class_int>`, expand\: :ref:`bool<class_bool>`\ )                                                                      |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                            | :ref:`set_column_expand_ratio<class_Tree_method_set_column_expand_ratio>`\ (\ column\: :ref:`int<class_int>`, ratio\: :ref:`int<class_int>`\ )                                                             |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                            | :ref:`set_column_title<class_Tree_method_set_column_title>`\ (\ column\: :ref:`int<class_int>`, title\: :ref:`String<class_String>`\ )                                                                     |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                            | :ref:`set_column_title_alignment<class_Tree_method_set_column_title_alignment>`\ (\ column\: :ref:`int<class_int>`, title_alignment\: :ref:`HorizontalAlignment<enum_@GlobalScope_HorizontalAlignment>`\ ) |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                            | :ref:`set_column_title_direction<class_Tree_method_set_column_title_direction>`\ (\ column\: :ref:`int<class_int>`, direction\: :ref:`TextDirection<enum_Control_TextDirection>`\ )                        |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                            | :ref:`set_column_title_language<class_Tree_method_set_column_title_language>`\ (\ column\: :ref:`int<class_int>`, language\: :ref:`String<class_String>`\ )                                                |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                            | :ref:`set_column_title_tooltip_text<class_Tree_method_set_column_title_tooltip_text>`\ (\ column\: :ref:`int<class_int>`, tooltip_text\: :ref:`String<class_String>`\ )                                    |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                            | :ref:`set_selected<class_Tree_method_set_selected>`\ (\ item\: :ref:`TreeItem<class_TreeItem>`, column\: :ref:`int<class_int>`\ )                                                                          |
+-------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```




## Theme Properties




```text
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`children_hl_line_color<class_Tree_theme_color_children_hl_line_color>`             | ``Color(0.27, 0.27, 0.27, 1)``      |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`custom_button_font_highlight<class_Tree_theme_color_custom_button_font_highlight>` | ``Color(0.95, 0.95, 0.95, 1)``      |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`drop_on_item_color<class_Tree_theme_color_drop_on_item_color>`                     | ``Color(1, 1, 1, 1)``               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`drop_position_color<class_Tree_theme_color_drop_position_color>`                   | ``Color(1, 1, 1, 1)``               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_color<class_Tree_theme_color_font_color>`                                     | ``Color(0.7, 0.7, 0.7, 1)``         |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_disabled_color<class_Tree_theme_color_font_disabled_color>`                   | ``Color(0.875, 0.875, 0.875, 0.5)`` |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_hovered_color<class_Tree_theme_color_font_hovered_color>`                     | ``Color(0.95, 0.95, 0.95, 1)``      |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_hovered_dimmed_color<class_Tree_theme_color_font_hovered_dimmed_color>`       | ``Color(0.875, 0.875, 0.875, 1)``   |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_hovered_selected_color<class_Tree_theme_color_font_hovered_selected_color>`   | ``Color(1, 1, 1, 1)``               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_outline_color<class_Tree_theme_color_font_outline_color>`                     | ``Color(0, 0, 0, 1)``               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_selected_color<class_Tree_theme_color_font_selected_color>`                   | ``Color(1, 1, 1, 1)``               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`guide_color<class_Tree_theme_color_guide_color>`                                   | ``Color(0.7, 0.7, 0.7, 0.25)``      |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`parent_hl_line_color<class_Tree_theme_color_parent_hl_line_color>`                 | ``Color(0.27, 0.27, 0.27, 1)``      |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`relationship_line_color<class_Tree_theme_color_relationship_line_color>`           | ``Color(0.27, 0.27, 0.27, 1)``      |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`scroll_hint_color<class_Tree_theme_color_scroll_hint_color>`                       | ``Color(0, 0, 0, 1)``               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`title_button_color<class_Tree_theme_color_title_button_color>`                     | ``Color(0.875, 0.875, 0.875, 1)``   |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`button_margin<class_Tree_theme_constant_button_margin>`                            | ``4``                               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`check_h_separation<class_Tree_theme_constant_check_h_separation>`                  | ``4``                               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`children_hl_line_width<class_Tree_theme_constant_children_hl_line_width>`          | ``1``                               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`dragging_unfold_wait_msec<class_Tree_theme_constant_dragging_unfold_wait_msec>`    | ``500``                             |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`draw_guides<class_Tree_theme_constant_draw_guides>`                                | ``1``                               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`draw_relationship_lines<class_Tree_theme_constant_draw_relationship_lines>`        | ``0``                               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`h_separation<class_Tree_theme_constant_h_separation>`                              | ``4``                               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`icon_h_separation<class_Tree_theme_constant_icon_h_separation>`                    | ``4``                               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`icon_max_width<class_Tree_theme_constant_icon_max_width>`                          | ``0``                               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`inner_item_margin_bottom<class_Tree_theme_constant_inner_item_margin_bottom>`      | ``0``                               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`inner_item_margin_left<class_Tree_theme_constant_inner_item_margin_left>`          | ``0``                               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`inner_item_margin_right<class_Tree_theme_constant_inner_item_margin_right>`        | ``0``                               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`inner_item_margin_top<class_Tree_theme_constant_inner_item_margin_top>`            | ``0``                               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`item_margin<class_Tree_theme_constant_item_margin>`                                | ``16``                              |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`outline_size<class_Tree_theme_constant_outline_size>`                              | ``0``                               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`parent_hl_line_margin<class_Tree_theme_constant_parent_hl_line_margin>`            | ``0``                               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`parent_hl_line_width<class_Tree_theme_constant_parent_hl_line_width>`              | ``1``                               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`relationship_line_width<class_Tree_theme_constant_relationship_line_width>`        | ``1``                               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`scroll_border<class_Tree_theme_constant_scroll_border>`                            | ``4``                               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`scroll_speed<class_Tree_theme_constant_scroll_speed>`                              | ``12``                              |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`scrollbar_h_separation<class_Tree_theme_constant_scrollbar_h_separation>`          | ``4``                               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`scrollbar_margin_bottom<class_Tree_theme_constant_scrollbar_margin_bottom>`        | ``-1``                              |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`scrollbar_margin_left<class_Tree_theme_constant_scrollbar_margin_left>`            | ``-1``                              |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`scrollbar_margin_right<class_Tree_theme_constant_scrollbar_margin_right>`          | ``-1``                              |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`scrollbar_margin_top<class_Tree_theme_constant_scrollbar_margin_top>`              | ``-1``                              |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`scrollbar_v_separation<class_Tree_theme_constant_scrollbar_v_separation>`          | ``4``                               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`v_separation<class_Tree_theme_constant_v_separation>`                              | ``4``                               |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Font<class_Font>`           | :ref:`font<class_Tree_theme_font_font>`                                                  |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Font<class_Font>`           | :ref:`title_button_font<class_Tree_theme_font_title_button_font>`                        |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`font_size<class_Tree_theme_font_size_font_size>`                                   |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`title_button_font_size<class_Tree_theme_font_size_title_button_font_size>`         |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`arrow<class_Tree_theme_icon_arrow>`                                                |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`arrow_collapsed<class_Tree_theme_icon_arrow_collapsed>`                            |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`arrow_collapsed_mirrored<class_Tree_theme_icon_arrow_collapsed_mirrored>`          |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`checked<class_Tree_theme_icon_checked>`                                            |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`checked_disabled<class_Tree_theme_icon_checked_disabled>`                          |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`indeterminate<class_Tree_theme_icon_indeterminate>`                                |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`indeterminate_disabled<class_Tree_theme_icon_indeterminate_disabled>`              |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`scroll_hint<class_Tree_theme_icon_scroll_hint>`                                    |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`select_arrow<class_Tree_theme_icon_select_arrow>`                                  |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`unchecked<class_Tree_theme_icon_unchecked>`                                        |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`unchecked_disabled<class_Tree_theme_icon_unchecked_disabled>`                      |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`updown<class_Tree_theme_icon_updown>`                                              |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`button_hover<class_Tree_theme_style_button_hover>`                                 |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`button_pressed<class_Tree_theme_style_button_pressed>`                             |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`cursor<class_Tree_theme_style_cursor>`                                             |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`cursor_unfocused<class_Tree_theme_style_cursor_unfocused>`                         |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`custom_button<class_Tree_theme_style_custom_button>`                               |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`custom_button_hover<class_Tree_theme_style_custom_button_hover>`                   |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`custom_button_pressed<class_Tree_theme_style_custom_button_pressed>`               |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`focus<class_Tree_theme_style_focus>`                                               |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`hovered<class_Tree_theme_style_hovered>`                                           |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`hovered_dimmed<class_Tree_theme_style_hovered_dimmed>`                             |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`hovered_selected<class_Tree_theme_style_hovered_selected>`                         |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`hovered_selected_focus<class_Tree_theme_style_hovered_selected_focus>`             |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`panel<class_Tree_theme_style_panel>`                                               |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`selected<class_Tree_theme_style_selected>`                                         |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`selected_focus<class_Tree_theme_style_selected_focus>`                             |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`title_button_hover<class_Tree_theme_style_title_button_hover>`                     |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`title_button_normal<class_Tree_theme_style_title_button_normal>`                   |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`title_button_pressed<class_Tree_theme_style_title_button_pressed>`                 |                                     |
+-----------------------------------+------------------------------------------------------------------------------------------+-------------------------------------+
```



----



## Signals




**button_clicked**\ (\ item\: [TreeItem](class_treeitem.md), column\: [int](class_int.md), id\: [int](class_int.md), mouse_button_index\: [int](class_int.md)\ ) `🔗`

Emitted when a button on the tree was pressed (see [TreeItem.add_button()](class_treeitem.md)).


----



**cell_selected**\ (\ ) `🔗`

Emitted when a cell is selected.


----



**check_propagated_to_item**\ (\ item\: [TreeItem](class_treeitem.md), column\: [int](class_int.md)\ ) `🔗`

Emitted when [TreeItem.propagate_check()](class_treeitem.md) is called. Connect to this signal to process the items that are affected when [TreeItem.propagate_check()](class_treeitem.md) is invoked. The order that the items affected will be processed is as follows: the item that invoked the method, children of that item, and finally parents of that item.


----



**column_title_clicked**\ (\ column\: [int](class_int.md), mouse_button_index\: [int](class_int.md)\ ) `🔗`

Emitted when a column's title is clicked with either [@GlobalScope.MOUSE_BUTTON_LEFT](class_@globalscope.md) or [@GlobalScope.MOUSE_BUTTON_RIGHT](class_@globalscope.md).


----



**custom_item_clicked**\ (\ mouse_button_index\: [int](class_int.md)\ ) `🔗`

Emitted when an item with [TreeItem.CELL_MODE_CUSTOM](class_treeitem.md) is clicked with a mouse button.


----



**custom_popup_edited**\ (\ arrow_clicked\: [bool](class_bool.md)\ ) `🔗`

Emitted when a cell with the [TreeItem.CELL_MODE_CUSTOM](class_treeitem.md) is clicked to be edited.


----



**empty_clicked**\ (\ click_position\: [Vector2](class_vector2.md), mouse_button_index\: [int](class_int.md)\ ) `🔗`

Emitted when a mouse button is clicked in the empty space of the tree.


----



**item_activated**\ (\ ) `🔗`

Emitted when an item is double-clicked, or selected with a `ui_accept` input event (e.g. using `Enter` or `Space` on the keyboard).


----



**item_collapsed**\ (\ item\: [TreeItem](class_treeitem.md)\ ) `🔗`

Emitted when an item is expanded or collapsed by clicking on the folding arrow or through code.

**Note:** Despite its name, this signal is also emitted when an item is expanded.


----



**item_edited**\ (\ ) `🔗`

Emitted when an item is edited.


----



**item_icon_double_clicked**\ (\ ) `🔗`

Emitted when an item's icon is double-clicked. For a signal that emits when any part of the item is double-clicked, see `item_activated`.


----



**item_mouse_selected**\ (\ mouse_position\: [Vector2](class_vector2.md), mouse_button_index\: [int](class_int.md)\ ) `🔗`

Emitted when an item is selected with a mouse button.


----



**item_selected**\ (\ ) `🔗`

Emitted when an item is selected.


----



**multi_selected**\ (\ item\: [TreeItem](class_treeitem.md), column\: [int](class_int.md), selected\: [bool](class_bool.md)\ ) `🔗`

Emitted instead of `item_selected` if `select_mode` is set to `SELECT_MULTI`.


----



**nothing_selected**\ (\ ) `🔗`

Emitted when a left mouse button click does not select any item.


----



## Enumerations




enum **SelectMode**: `🔗`




Allows selection of a single cell at a time. From the perspective of items, only a single item is allowed to be selected. And there is only one column selected in the selected item.

The focus cursor is always hidden in this mode, but it is positioned at the current selection, making the currently selected item the currently focused item.




Allows selection of a single row at a time. From the perspective of items, only a single items is allowed to be selected. And all the columns are selected in the selected item.

The focus cursor is always hidden in this mode, but it is positioned at the first column of the current selection, making the currently selected item the currently focused item.




Allows selection of multiple cells at the same time. From the perspective of items, multiple items are allowed to be selected. And there can be multiple columns selected in each selected item.

The focus cursor is visible in this mode, the item or column under the cursor is not necessarily selected.


----



enum **DropModeFlags**: `🔗`




Disables all drop sections.

**Note:** This is the default flag, it has no effect when combined with other flags.




Enables the "on item" drop section. This drop section covers the entire item.

When combined with `DROP_MODE_INBETWEEN`, this drop section halves in height and stays centered vertically.




Enables "above item" and "below item" drop sections. The "above item" drop section covers the top half of the item, while the "below item" drop section covers the bottom half, and extends downward to the left of any children.

When combined with `DROP_MODE_ON_ITEM`, these drop sections halve in height and stay at the top and bottom respectively.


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

If `true`, the currently selected cell may be selected again.


----





- |void| **set_allow_rmb_select**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_allow_rmb_select**\ (\ )

If `true`, a right mouse button click can select items.


----





- |void| **set_allow_search**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_allow_search**\ (\ )

If `true`, allows navigating the **Tree** with letter keys through incremental search.


----





- |void| **set_auto_tooltip**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_auto_tooltip_enabled**\ (\ )

If `true`, tree items with no tooltip assigned display their text as their tooltip. See also [TreeItem.get_tooltip_text()](class_treeitem.md) and [TreeItem.get_button_tooltip_text()](class_treeitem.md).


----





- |void| **set_column_titles_visible**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **are_column_titles_visible**\ (\ )

If `true`, column titles are visible.


----





- |void| **set_columns**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_columns**\ (\ )

The number of columns.

Prints an error and does not allow setting the columns during mouse selection.


----





- |void| **set_drop_mode_flags**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_drop_mode_flags**\ (\ )

The drop mode as an OR combination of flags. See `DropModeFlags` constants. Once dropping is done, reverts to `DROP_MODE_DISABLED`. Setting this during [Control._can_drop_data()](class_control.md) is recommended.

This controls the drop sections, i.e. the decision and drawing of possible drop locations based on the mouse position.


----





- |void| **set_enable_drag_unfolding**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_drag_unfolding_enabled**\ (\ )

If `true`, tree items will unfold when hovered over during a drag-and-drop. The delay for when this happens is dictated by `dragging_unfold_wait_msec`.


----





- |void| **set_enable_recursive_folding**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_recursive_folding_enabled**\ (\ )

If `true`, recursive folding is enabled for this **Tree**. Holding down `Shift` while clicking the fold arrow or using `ui_right`/`ui_left` shortcuts collapses or uncollapses the [TreeItem](class_treeitem.md) and all its descendants.


----





- |void| **set_hide_folding**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_folding_hidden**\ (\ )

If `true`, the folding arrow is hidden.


----





- |void| **set_hide_root**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_root_hidden**\ (\ )

If `true`, the tree's root is hidden.


----





- |void| **set_scroll_hint_mode**\ (\ value\: `ScrollHintMode`\ )
- `ScrollHintMode` **get_scroll_hint_mode**\ (\ )

The way which scroll hints (indicators that show that the content can still be scrolled in a certain direction) will be shown.


----





- |void| **set_h_scroll_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_h_scroll_enabled**\ (\ )

If `true`, enables horizontal scrolling.


----





- |void| **set_v_scroll_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_v_scroll_enabled**\ (\ )

If `true`, enables vertical scrolling.


----





- |void| **set_select_mode**\ (\ value\: `SelectMode`\ )
- `SelectMode` **get_select_mode**\ (\ )

Allows single or multiple selection. See the `SelectMode` constants.


----





- |void| **set_tile_scroll_hint**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_scroll_hint_tiled**\ (\ )

If `true`, the scroll hint texture will be tiled instead of stretched. See `scroll_hint_mode`.


----



## Method Descriptions




|void| **clear**\ (\ ) `🔗`

Clears the tree. This removes all items.

Prints an error and does not allow clearing the tree if called during mouse selection.


----




Creates an item in the tree and adds it as a child of `parent`, which can be either a valid [TreeItem](class_treeitem.md) or `null`.

If `parent` is `null`, the root item will be the parent, or the new item will be the root itself if the tree is empty.

The new item will be the `index`-th child of parent, or it will be the last child if there are not enough siblings.

Prints an error and returns `null` if called during mouse selection, or if the `parent` does not belong to this tree.


----



|void| **deselect_all**\ (\ ) `🔗`

Deselects all tree items (rows and columns). In `SELECT_MULTI` mode also removes selection cursor.


----




Edits the selected tree item as if it was clicked.

Either the item must be set editable with [TreeItem.set_editable()](class_treeitem.md) or `force_edit` must be `true`.

Returns `true` if the item could be edited. Fails if no item is selected.


----



|void| **ensure_cursor_is_visible**\ (\ ) `🔗`

Makes the currently focused cell visible.

This will scroll the tree if necessary. In `SELECT_ROW` mode, this will not do horizontal scrolling, as all the cells in the selected row is focused logically.

**Note:** Despite the name of this method, the focus cursor itself is only visible in `SELECT_MULTI` mode.


----




Returns the button ID at `position`, or -1 if no button is there.


----




Returns the column index at `position`, or -1 if no item is there.


----




Returns the expand ratio assigned to the column.


----




Returns the column's title.


----




Returns the column title alignment.


----




Returns column title base writing direction.


----




Returns column title language code.


----




Returns the column title's tooltip text.


----




Returns the column's width in pixels.


----




Returns the internal canvas item designated for custom drawing. See [TreeItem.set_custom_draw_callback()](class_treeitem.md).

**Note:** This canvas item clears automatically on each Tree draw call.


----




Returns the rectangle for custom popups. Helper to create custom cell controls that display a popup. See [TreeItem.set_cell_mode()](class_treeitem.md).


----




Returns the drop section at `position`, as permitted by enabled `DropModeFlags`.

- `-1` if the position is **above** the item. Typically used to insert as the item's previous sibling.

- `0` if the position is **on** the item. Typically used to insert as the item's last child.

- `1` if the position is **below** the item, when the item has no children. Typically used to insert as the item's next sibling. If the item *does* have children, this section is still reachable by hovering to the left of the item's collapse arrow, and below.

- `2` if the position is **below** the item, when the item has children. Typically used to insert as the item's first child.

- `-100` if the position is not over any item, or no `DropModeFlags` are set.

See `DropModeFlags` for a description of each drop region. To get the item which the returned drop section refers to, use `get_item_at_position()`.


----




Returns the currently edited item. Can be used with `item_edited` to get the item that was modified.




```gdscript
func _ready():
    $Tree.item_edited.connect(on_Tree_item_edited)

func on_Tree_item_edited():
    print($Tree.get_edited()) # This item just got edited (e.g. checked).
```


```csharp
public override void _Ready()
{
    GetNode<Tree>("Tree").ItemEdited += OnTreeItemEdited;
}

public void OnTreeItemEdited()
{
    GD.Print(GetNode<Tree>("Tree").GetEdited()); // This item just got edited (e.g. checked).
}
```


----




Returns the column for the currently edited item.


----




Returns the rectangle area for the specified [TreeItem](class_treeitem.md). If `column` is specified, only get the position and size of that column, otherwise get the rectangle containing all columns. If a button index is specified, the rectangle of that button will be returned.


----




Returns the tree item at the specified position (relative to the tree origin position).


----




Returns the next selected [TreeItem](class_treeitem.md) after the given one, or `null` if the end is reached.

If `from` is `null`, this returns the first selected item.


----




Returns the last pressed button's index.


----




Returns the tree's root item, or `null` if the tree is empty.


----




Returns the current scrolling position.


----




Returns the currently focused item, or `null` if no item is focused.

In `SELECT_ROW` and `SELECT_SINGLE` modes, the focused item is same as the selected item. In `SELECT_MULTI` mode, the focused item is the item under the focus cursor, not necessarily selected.

To get the currently selected item(s), use `get_next_selected()`.


----




Returns the currently focused column, or -1 if no column is focused.

In `SELECT_SINGLE` mode, the focused column is the selected column. In `SELECT_ROW` mode, the focused column is always 0 if any item is selected. In `SELECT_MULTI` mode, the focused column is the column under the focus cursor, and there are not necessarily any column selected.

To tell whether a column of an item is selected, use [TreeItem.is_selected()](class_treeitem.md).


----




Returns `true` if the column has enabled clipping (see `set_column_clip_content()`).


----




Returns `true` if the column has enabled expanding (see `set_column_expand()`).


----



|void| **scroll_to_item**\ (\ item\: [TreeItem](class_treeitem.md), center_on_item\: [bool](class_bool.md) = false\ ) `🔗`

Causes the **Tree** to jump to the specified [TreeItem](class_treeitem.md).


----



|void| **set_column_clip_content**\ (\ column\: [int](class_int.md), enable\: [bool](class_bool.md)\ ) `🔗`

Allows to enable clipping for column's content, making the content size ignored.


----



|void| **set_column_custom_minimum_width**\ (\ column\: [int](class_int.md), min_width\: [int](class_int.md)\ ) `🔗`

Overrides the calculated minimum width of a column. It can be set to `0` to restore the default behavior. Columns that have the "Expand" flag will use their "min_width" in a similar fashion to [Control.size_flags_stretch_ratio](class_control.md).


----



|void| **set_column_expand**\ (\ column\: [int](class_int.md), expand\: [bool](class_bool.md)\ ) `🔗`

If `true`, the column will have the "Expand" flag of [Control](class_control.md). Columns that have the "Expand" flag will use their expand ratio in a similar fashion to [Control.size_flags_stretch_ratio](class_control.md) (see `set_column_expand_ratio()`).


----



|void| **set_column_expand_ratio**\ (\ column\: [int](class_int.md), ratio\: [int](class_int.md)\ ) `🔗`

Sets the relative expand ratio for a column. See `set_column_expand()`.


----



|void| **set_column_title**\ (\ column\: [int](class_int.md), title\: [String](class_string.md)\ ) `🔗`

Sets the title of a column.


----



|void| **set_column_title_alignment**\ (\ column\: [int](class_int.md), title_alignment\: [HorizontalAlignment](class_@globalscope.md)\ ) `🔗`

Sets the column title alignment. Note that [@GlobalScope.HORIZONTAL_ALIGNMENT_FILL](class_@globalscope.md) is not supported for column titles.


----



|void| **set_column_title_direction**\ (\ column\: [int](class_int.md), direction\: [TextDirection](class_control.md)\ ) `🔗`

Sets column title base writing direction.


----



|void| **set_column_title_language**\ (\ column\: [int](class_int.md), language\: [String](class_string.md)\ ) `🔗`

Sets the language code of the given `column`'s title to `language`. This is used for line-breaking and text shaping algorithms. If `language` is empty, the current locale is used.


----



|void| **set_column_title_tooltip_text**\ (\ column\: [int](class_int.md), tooltip_text\: [String](class_string.md)\ ) `🔗`

Sets the column title's tooltip text.


----



|void| **set_selected**\ (\ item\: [TreeItem](class_treeitem.md), column\: [int](class_int.md)\ ) `🔗`

Selects the specified [TreeItem](class_treeitem.md) and column.


----



## Theme Property Descriptions





The [Color](class_color.md) of the relationship lines between the selected [TreeItem](class_treeitem.md) and its children.


----




Text [Color](class_color.md) for a [TreeItem.CELL_MODE_CUSTOM](class_treeitem.md) mode cell when it's hovered.


----






----






----




Default text [Color](class_color.md) of the item.


----




Text [Color](class_color.md) for a [TreeItem.CELL_MODE_CHECK](class_treeitem.md) mode cell when it's non-editable (see [TreeItem.set_editable()](class_treeitem.md)).


----




Text [Color](class_color.md) used when the item is hovered and not selected yet.


----




Text [Color](class_color.md) used when the item is hovered, while a button of the same item is hovered as the same time.


----




Text [Color](class_color.md) used when the item is hovered and selected.


----




The tint of text outline of the item.


----




Text [Color](class_color.md) used when the item is selected.


----






----




The [Color](class_color.md) of the relationship lines between the selected [TreeItem](class_treeitem.md) and its parents.


----




The default [Color](class_color.md) of the relationship lines.


----






----




Default text [Color](class_color.md) of the title button.


----




The horizontal space between each button in a cell.


----




The horizontal space between the checkbox and the text in a [TreeItem.CELL_MODE_CHECK](class_treeitem.md) mode cell.


----




The width of the relationship lines between the selected [TreeItem](class_treeitem.md) and its children.


----




During a drag-and-drop, this is how many milliseconds to wait over a section before the section unfolds.


----




Draws the guidelines if not zero, this acts as a boolean. The guideline is a horizontal line drawn at the bottom of each item.


----




Draws the relationship lines if not zero, this acts as a boolean. Relationship lines are drawn at the start of child items to show hierarchy.


----




The horizontal space between item cells. This is also used as the margin at the start of an item when folding is disabled.


----




The horizontal space between the icon and the text in item's cells.


----




The maximum allowed width of the icon in item's cells. This limit is applied on top of the default size of the icon, but before the value set with [TreeItem.set_icon_max_width()](class_treeitem.md). The height is adjusted according to the icon's ratio.


----




The inner bottom margin of a cell.


----




The inner left margin of a cell.


----




The inner right margin of a cell.


----




The inner top margin of a cell.


----




The horizontal margin at the start of an item. This is used when folding is enabled for the item.


----




The size of the text outline.

**Note:** If using a font with [FontFile.multichannel_signed_distance_field](class_fontfile.md) enabled, its [FontFile.msdf_pixel_range](class_fontfile.md) must be set to at least *twice* the value of `outline_size` for outline rendering to look correct. Otherwise, the outline may appear to be cut off earlier than intended.


----




The space between the parent relationship lines for the selected [TreeItem](class_treeitem.md) and the relationship lines to its siblings that are not selected.


----




The width of the relationship lines between the selected [TreeItem](class_treeitem.md) and its parents.


----




The default width of the relationship lines.


----




The maximum distance between the mouse cursor and the control's border to trigger border scrolling when dragging.


----




The speed of border scrolling.


----




The horizontal separation of tree content and scrollbar.


----




The bottom margin of the scrollbars. When negative, uses `panel` bottom margin.


----




The left margin of the horizontal scrollbar. When negative, uses `panel` left margin.


----




The right margin of the scrollbars. When negative, uses `panel` right margin.


----




The top margin of the vertical scrollbar. When negative, uses `panel` top margin.


----




The vertical separation of tree content and scrollbar.


----




The vertical padding inside each item, i.e. the distance between the item's content and top/bottom border.


----






----






----




Font size of the item's text.


----




Font size of the title button's text.


----




The arrow icon used when a foldable item is not collapsed.


----




The arrow icon used when a foldable item is collapsed (for left-to-right layouts).


----




The arrow icon used when a foldable item is collapsed (for right-to-left layouts).


----




The check icon to display when the [TreeItem.CELL_MODE_CHECK](class_treeitem.md) mode cell is checked and editable (see [TreeItem.set_editable()](class_treeitem.md)).


----




The check icon to display when the [TreeItem.CELL_MODE_CHECK](class_treeitem.md) mode cell is checked and non-editable (see [TreeItem.set_editable()](class_treeitem.md)).


----




The check icon to display when the [TreeItem.CELL_MODE_CHECK](class_treeitem.md) mode cell is indeterminate and editable (see [TreeItem.set_editable()](class_treeitem.md)).


----




The check icon to display when the [TreeItem.CELL_MODE_CHECK](class_treeitem.md) mode cell is indeterminate and non-editable (see [TreeItem.set_editable()](class_treeitem.md)).


----




The indicator that will be shown when the content can still be scrolled. See `scroll_hint_mode`.


----




The arrow icon to display for the [TreeItem.CELL_MODE_RANGE](class_treeitem.md) mode cell.


----




The check icon to display when the [TreeItem.CELL_MODE_CHECK](class_treeitem.md) mode cell is unchecked and editable (see [TreeItem.set_editable()](class_treeitem.md)).


----




The check icon to display when the [TreeItem.CELL_MODE_CHECK](class_treeitem.md) mode cell is unchecked and non-editable (see [TreeItem.set_editable()](class_treeitem.md)).


----




The updown arrow icon to display for the [TreeItem.CELL_MODE_RANGE](class_treeitem.md) mode cell.


----






----






----






----






----




Default [StyleBox](class_stylebox.md) for a [TreeItem.CELL_MODE_CUSTOM](class_treeitem.md) mode cell when button is enabled with [TreeItem.set_custom_as_button()](class_treeitem.md).


----






----






----




The focused style for the **Tree**, drawn on top of everything.


----






----






----






----






----




The background style for the **Tree**.


----






----






----






----




Default [StyleBox](class_stylebox.md) for the title button.


----

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [TreeItem](class_treeitem.md) · [LineEdit](class_lineedit.md) · [ItemList](class_itemlist.md) · [PopupMenu](class_popupmenu.md) · [ProjectSettings](class_projectsettings.md) · [bool](class_bool.md) · [int](class_int.md) · [Vector2](class_vector2.md) · [String](class_string.md) · [@GlobalScope](class_@globalscope.md) · [RID](class_rid.md) · [Rect2](class_rect2.md) · [Color](class_color.md) · [Font](class_font.md) · [Texture2D](class_texture2d.md) · [StyleBox](class_stylebox.md) · [FontFile](class_fontfile.md)
