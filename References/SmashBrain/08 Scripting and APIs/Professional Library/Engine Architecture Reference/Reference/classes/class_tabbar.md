---
title: "Godot 4.7 - TabBar"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_tabbar.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_tabbar.rst) · [Unmodified local source](../../Source%20Files/classes/class_tabbar.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# TabBar


**Inherits:** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A control that provides a horizontal bar with tabs.



## Description


A control that provides a horizontal bar with tabs. Similar to [TabContainer](class_tabcontainer.md) but is only in charge of drawing tabs, not interacting with children.



## Properties




```text
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                               | :ref:`clip_tabs<class_TabBar_property_clip_tabs>`                                 | ``true``                                                            |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                               | :ref:`close_with_middle_mouse<class_TabBar_property_close_with_middle_mouse>`     | ``true``                                                            |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`int<class_int>`                                                 | :ref:`current_tab<class_TabBar_property_current_tab>`                             | ``-1``                                                              |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                               | :ref:`deselect_enabled<class_TabBar_property_deselect_enabled>`                   | ``false``                                                           |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                               | :ref:`drag_to_rearrange_enabled<class_TabBar_property_drag_to_rearrange_enabled>` | ``false``                                                           |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`FocusMode<enum_Control_FocusMode>`                              | focus_mode                                                                        | ``2`` (overrides :ref:`Control<class_Control_property_focus_mode>`) |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`int<class_int>`                                                 | :ref:`max_tab_width<class_TabBar_property_max_tab_width>`                         | ``0``                                                               |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                               | :ref:`scroll_to_selected<class_TabBar_property_scroll_to_selected>`               | ``true``                                                            |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                               | :ref:`scrolling_enabled<class_TabBar_property_scrolling_enabled>`                 | ``true``                                                            |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                               | :ref:`select_with_rmb<class_TabBar_property_select_with_rmb>`                     | ``false``                                                           |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                               | :ref:`switch_on_drag_hover<class_TabBar_property_switch_on_drag_hover>`           | ``true``                                                            |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`AlignmentMode<enum_TabBar_AlignmentMode>`                       | :ref:`tab_alignment<class_TabBar_property_tab_alignment>`                         | ``0``                                                               |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`CloseButtonDisplayPolicy<enum_TabBar_CloseButtonDisplayPolicy>` | :ref:`tab_close_display_policy<class_TabBar_property_tab_close_display_policy>`   | ``0``                                                               |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`int<class_int>`                                                 | :ref:`tab_count<class_TabBar_property_tab_count>`                                 | ``0``                                                               |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                               | :ref:`tab_{index}/disabled<class_TabBar_property_tab_{index}/disabled>`           | ``false``                                                           |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>`                                     | :ref:`tab_{index}/icon<class_TabBar_property_tab_{index}/icon>`                   |                                                                     |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`String<class_String>`                                           | :ref:`tab_{index}/title<class_TabBar_property_tab_{index}/title>`                 | ``""``                                                              |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`String<class_String>`                                           | :ref:`tab_{index}/tooltip<class_TabBar_property_tab_{index}/tooltip>`             | ``""``                                                              |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`int<class_int>`                                                 | :ref:`tabs_rearrange_group<class_TabBar_property_tabs_rearrange_group>`           | ``-1``                                                              |
+-----------------------------------------------------------------------+-----------------------------------------------------------------------------------+---------------------------------------------------------------------+
```




## Methods




```text
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                           | :ref:`add_tab<class_TabBar_method_add_tab>`\ (\ title\: :ref:`String<class_String>` = "", icon\: :ref:`Texture2D<class_Texture2D>` = null\ )                                   |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                           | :ref:`clear_tabs<class_TabBar_method_clear_tabs>`\ (\ )                                                                                                                        |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                           | :ref:`ensure_tab_visible<class_TabBar_method_ensure_tab_visible>`\ (\ idx\: :ref:`int<class_int>`\ )                                                                           |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                          | :ref:`get_offset_buttons_visible<class_TabBar_method_get_offset_buttons_visible>`\ (\ ) |const|                                                                                |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                            | :ref:`get_previous_tab<class_TabBar_method_get_previous_tab>`\ (\ ) |const|                                                                                                    |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>`                | :ref:`get_tab_button_icon<class_TabBar_method_get_tab_button_icon>`\ (\ tab_idx\: :ref:`int<class_int>`\ ) |const|                                                             |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>`                | :ref:`get_tab_icon<class_TabBar_method_get_tab_icon>`\ (\ tab_idx\: :ref:`int<class_int>`\ ) |const|                                                                           |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                            | :ref:`get_tab_icon_max_width<class_TabBar_method_get_tab_icon_max_width>`\ (\ tab_idx\: :ref:`int<class_int>`\ ) |const|                                                       |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                            | :ref:`get_tab_idx_at_point<class_TabBar_method_get_tab_idx_at_point>`\ (\ point\: :ref:`Vector2<class_Vector2>`\ ) |const|                                                     |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                      | :ref:`get_tab_language<class_TabBar_method_get_tab_language>`\ (\ tab_idx\: :ref:`int<class_int>`\ ) |const|                                                                   |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`                    | :ref:`get_tab_metadata<class_TabBar_method_get_tab_metadata>`\ (\ tab_idx\: :ref:`int<class_int>`\ ) |const|                                                                   |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                            | :ref:`get_tab_offset<class_TabBar_method_get_tab_offset>`\ (\ ) |const|                                                                                                        |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Rect2<class_Rect2>`                        | :ref:`get_tab_rect<class_TabBar_method_get_tab_rect>`\ (\ tab_idx\: :ref:`int<class_int>`\ ) |const|                                                                           |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TextDirection<enum_Control_TextDirection>` | :ref:`get_tab_text_direction<class_TabBar_method_get_tab_text_direction>`\ (\ tab_idx\: :ref:`int<class_int>`\ ) |const|                                                       |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                      | :ref:`get_tab_title<class_TabBar_method_get_tab_title>`\ (\ tab_idx\: :ref:`int<class_int>`\ ) |const|                                                                         |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                      | :ref:`get_tab_tooltip<class_TabBar_method_get_tab_tooltip>`\ (\ tab_idx\: :ref:`int<class_int>`\ ) |const|                                                                     |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                          | :ref:`is_tab_disabled<class_TabBar_method_is_tab_disabled>`\ (\ tab_idx\: :ref:`int<class_int>`\ ) |const|                                                                     |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                          | :ref:`is_tab_hidden<class_TabBar_method_is_tab_hidden>`\ (\ tab_idx\: :ref:`int<class_int>`\ ) |const|                                                                         |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                           | :ref:`move_tab<class_TabBar_method_move_tab>`\ (\ from\: :ref:`int<class_int>`, to\: :ref:`int<class_int>`\ )                                                                  |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                           | :ref:`remove_tab<class_TabBar_method_remove_tab>`\ (\ tab_idx\: :ref:`int<class_int>`\ )                                                                                       |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                          | :ref:`select_next_available<class_TabBar_method_select_next_available>`\ (\ )                                                                                                  |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                          | :ref:`select_previous_available<class_TabBar_method_select_previous_available>`\ (\ )                                                                                          |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                           | :ref:`set_tab_button_icon<class_TabBar_method_set_tab_button_icon>`\ (\ tab_idx\: :ref:`int<class_int>`, icon\: :ref:`Texture2D<class_Texture2D>`\ )                           |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                           | :ref:`set_tab_disabled<class_TabBar_method_set_tab_disabled>`\ (\ tab_idx\: :ref:`int<class_int>`, disabled\: :ref:`bool<class_bool>`\ )                                       |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                           | :ref:`set_tab_hidden<class_TabBar_method_set_tab_hidden>`\ (\ tab_idx\: :ref:`int<class_int>`, hidden\: :ref:`bool<class_bool>`\ )                                             |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                           | :ref:`set_tab_icon<class_TabBar_method_set_tab_icon>`\ (\ tab_idx\: :ref:`int<class_int>`, icon\: :ref:`Texture2D<class_Texture2D>`\ )                                         |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                           | :ref:`set_tab_icon_max_width<class_TabBar_method_set_tab_icon_max_width>`\ (\ tab_idx\: :ref:`int<class_int>`, width\: :ref:`int<class_int>`\ )                                |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                           | :ref:`set_tab_language<class_TabBar_method_set_tab_language>`\ (\ tab_idx\: :ref:`int<class_int>`, language\: :ref:`String<class_String>`\ )                                   |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                           | :ref:`set_tab_metadata<class_TabBar_method_set_tab_metadata>`\ (\ tab_idx\: :ref:`int<class_int>`, metadata\: :ref:`Variant<class_Variant>`\ )                                 |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                           | :ref:`set_tab_text_direction<class_TabBar_method_set_tab_text_direction>`\ (\ tab_idx\: :ref:`int<class_int>`, direction\: :ref:`TextDirection<enum_Control_TextDirection>`\ ) |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                           | :ref:`set_tab_title<class_TabBar_method_set_tab_title>`\ (\ tab_idx\: :ref:`int<class_int>`, title\: :ref:`String<class_String>`\ )                                            |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                           | :ref:`set_tab_tooltip<class_TabBar_method_set_tab_tooltip>`\ (\ tab_idx\: :ref:`int<class_int>`, tooltip\: :ref:`String<class_String>`\ )                                      |
+--------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```




## Theme Properties




```text
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`drop_mark_color<class_TabBar_theme_color_drop_mark_color>`                  | ``Color(1, 1, 1, 1)``               |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_disabled_color<class_TabBar_theme_color_font_disabled_color>`          | ``Color(0.875, 0.875, 0.875, 0.5)`` |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_hovered_color<class_TabBar_theme_color_font_hovered_color>`            | ``Color(0.95, 0.95, 0.95, 1)``      |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_outline_color<class_TabBar_theme_color_font_outline_color>`            | ``Color(0, 0, 0, 1)``               |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_selected_color<class_TabBar_theme_color_font_selected_color>`          | ``Color(0.95, 0.95, 0.95, 1)``      |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_unselected_color<class_TabBar_theme_color_font_unselected_color>`      | ``Color(0.7, 0.7, 0.7, 1)``         |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`icon_disabled_color<class_TabBar_theme_color_icon_disabled_color>`          | ``Color(1, 1, 1, 1)``               |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`icon_hovered_color<class_TabBar_theme_color_icon_hovered_color>`            | ``Color(1, 1, 1, 1)``               |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`icon_selected_color<class_TabBar_theme_color_icon_selected_color>`          | ``Color(1, 1, 1, 1)``               |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`icon_unselected_color<class_TabBar_theme_color_icon_unselected_color>`      | ``Color(1, 1, 1, 1)``               |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`h_separation<class_TabBar_theme_constant_h_separation>`                     | ``4``                               |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`hover_switch_wait_msec<class_TabBar_theme_constant_hover_switch_wait_msec>` | ``500``                             |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`icon_max_width<class_TabBar_theme_constant_icon_max_width>`                 | ``0``                               |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`outline_size<class_TabBar_theme_constant_outline_size>`                     | ``0``                               |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`tab_separation<class_TabBar_theme_constant_tab_separation>`                 | ``0``                               |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Font<class_Font>`           | :ref:`font<class_TabBar_theme_font_font>`                                         |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`font_size<class_TabBar_theme_font_size_font_size>`                          |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`close<class_TabBar_theme_icon_close>`                                       |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`decrement<class_TabBar_theme_icon_decrement>`                               |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`decrement_highlight<class_TabBar_theme_icon_decrement_highlight>`           |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`drop_mark<class_TabBar_theme_icon_drop_mark>`                               |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`increment<class_TabBar_theme_icon_increment>`                               |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`increment_highlight<class_TabBar_theme_icon_increment_highlight>`           |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`button_highlight<class_TabBar_theme_style_button_highlight>`                |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`button_pressed<class_TabBar_theme_style_button_pressed>`                    |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`tab_disabled<class_TabBar_theme_style_tab_disabled>`                        |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`tab_focus<class_TabBar_theme_style_tab_focus>`                              |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`tab_hovered<class_TabBar_theme_style_tab_hovered>`                          |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`tab_selected<class_TabBar_theme_style_tab_selected>`                        |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`tab_unselected<class_TabBar_theme_style_tab_unselected>`                    |                                     |
+-----------------------------------+-----------------------------------------------------------------------------------+-------------------------------------+
```



----



## Signals




**active_tab_rearranged**\ (\ idx_to\: [int](class_int.md)\ ) `🔗`

Emitted when the active tab is rearranged via mouse drag. See `drag_to_rearrange_enabled`.


----



**tab_button_pressed**\ (\ tab\: [int](class_int.md)\ ) `🔗`

Emitted when a tab's right button is pressed. See `set_tab_button_icon()`.


----



**tab_changed**\ (\ tab\: [int](class_int.md)\ ) `🔗`

Emitted when switching to another tab.


----



**tab_clicked**\ (\ tab\: [int](class_int.md)\ ) `🔗`

Emitted when a tab is clicked, even if it is the current tab.


----



**tab_close_pressed**\ (\ tab\: [int](class_int.md)\ ) `🔗`

Emitted when a tab's close button is pressed or, if `close_with_middle_mouse` is `true`, when middle-clicking on a tab.

**Note:** Tabs are not removed automatically; this behavior needs to be coded manually. For example:




```gdscript
$TabBar.tab_close_pressed.connect($TabBar.remove_tab)
```


```csharp
GetNode<TabBar>("TabBar").TabClosePressed += GetNode<TabBar>("TabBar").RemoveTab;
```


----



**tab_hovered**\ (\ tab\: [int](class_int.md)\ ) `🔗`

Emitted when a tab is hovered by the mouse.


----



**tab_rmb_clicked**\ (\ tab\: [int](class_int.md)\ ) `🔗`

Emitted when a tab is right-clicked.


----



**tab_selected**\ (\ tab\: [int](class_int.md)\ ) `🔗`

Emitted when a tab is selected via click, directional input, or script, even if it is the current tab.


----



## Enumerations




enum **AlignmentMode**: `🔗`




Aligns tabs to the left.




Aligns tabs in the middle.




Aligns tabs to the right.




Represents the size of the `AlignmentMode` enum.


----



enum **CloseButtonDisplayPolicy**: `🔗`




Never show the close buttons.




Only show the close button on the currently active tab.




Show the close button on all tabs.




Represents the size of the `CloseButtonDisplayPolicy` enum.


----



## Property Descriptions






- |void| **set_clip_tabs**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_clip_tabs**\ (\ )

If `true`, tabs overflowing this node's width will be hidden, displaying two navigation buttons instead. Otherwise, this node's minimum size is updated so that all tabs are visible.


----





- |void| **set_close_with_middle_mouse**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_close_with_middle_mouse**\ (\ )

If `true`, middle-clicking on a tab will emit the `tab_close_pressed` signal.


----





- |void| **set_current_tab**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_current_tab**\ (\ )

The index of the current selected tab. A value of `-1` means that no tab is selected and can only be set when `deselect_enabled` is `true` or if all tabs are hidden or disabled.


----





- |void| **set_deselect_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_deselect_enabled**\ (\ )

If `true`, all tabs can be deselected so that no tab is selected. Click on the current tab to deselect it.


----





- |void| **set_drag_to_rearrange_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_drag_to_rearrange_enabled**\ (\ )

If `true`, tabs can be rearranged with mouse drag.


----





- |void| **set_max_tab_width**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_max_tab_width**\ (\ )

Sets the maximum width which all tabs should be limited to. Unlimited if set to `0`.


----





- |void| **set_scroll_to_selected**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_scroll_to_selected**\ (\ )

If `true`, the tab offset will be changed to keep the currently selected tab visible.


----





- |void| **set_scrolling_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_scrolling_enabled**\ (\ )

if `true`, the mouse's scroll wheel can be used to navigate the scroll view.


----





- |void| **set_select_with_rmb**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_select_with_rmb**\ (\ )

If `true`, enables selecting a tab with the right mouse button.


----





- |void| **set_switch_on_drag_hover**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_switch_on_drag_hover**\ (\ )

If `true`, hovering over a tab while dragging something will switch to that tab. Does not have effect when hovering another tab to rearrange. The delay for when this happens is dictated by `hover_switch_wait_msec`.


----





- |void| **set_tab_alignment**\ (\ value\: `AlignmentMode`\ )
- `AlignmentMode` **get_tab_alignment**\ (\ )

The horizontal alignment of the tabs.


----





- |void| **set_tab_close_display_policy**\ (\ value\: `CloseButtonDisplayPolicy`\ )
- `CloseButtonDisplayPolicy` **get_tab_close_display_policy**\ (\ )

When the close button will appear on the tabs.


----





- |void| **set_tab_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_tab_count**\ (\ )

The number of tabs currently in the bar.


----




If `true`, the tab at `index` is disabled.

**Note:** `index` is a value in the `0 .. tab_count - 1` range.


----




If `true`, the tab at `index` is hidden.

**Note:** `index` is a value in the `0 .. tab_count - 1` range.


----




The title text of the tab at `index`.

**Note:** `index` is a value in the `0 .. tab_count - 1` range.


----




The tooltip text of the tab at `index`.

**Note:** `index` is a value in the `0 .. tab_count - 1` range.


----





- |void| **set_tabs_rearrange_group**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_tabs_rearrange_group**\ (\ )

**TabBar**\ s with the same rearrange group ID will allow dragging the tabs between them. Enable drag with `drag_to_rearrange_enabled`.

Setting this to `-1` will disable rearranging between **TabBar**\ s.


----



## Method Descriptions




|void| **add_tab**\ (\ title\: [String](class_string.md) = "", icon\: [Texture2D](class_texture2d.md) = null\ ) `🔗`

Adds a new tab.


----



|void| **clear_tabs**\ (\ ) `🔗`

Clears all tabs.


----



|void| **ensure_tab_visible**\ (\ idx\: [int](class_int.md)\ ) `🔗`

Moves the scroll view to make the tab visible.


----




Returns `true` if the offset buttons (the ones that appear when there's not enough space for all tabs) are visible.


----




Returns the previously active tab index.


----




Returns the icon for the right button of the tab at index `tab_idx` or `null` if the right button has no icon.


----




Returns the icon for the tab at index `tab_idx` or `null` if the tab has no icon.


----




Returns the maximum allowed width of the icon for the tab at index `tab_idx`.


----




Returns the index of the tab at local coordinates `point`. Returns `-1` if the point is outside the control boundaries or if there's no tab at the queried position.


----




Returns tab title language code.


----




Returns the metadata value set to the tab at index `tab_idx` using `set_tab_metadata()`. If no metadata was previously set, returns `null` by default.


----




Returns the number of hidden tabs offsetted to the left.


----




Returns tab [Rect2](class_rect2.md) with local position and size.


----




Returns tab title text base writing direction.


----




Returns the title of the tab at index `tab_idx`.


----




Returns the tooltip text of the tab at index `tab_idx`.


----




Returns `true` if the tab at index `tab_idx` is disabled.


----




Returns `true` if the tab at index `tab_idx` is hidden.


----



|void| **move_tab**\ (\ from\: [int](class_int.md), to\: [int](class_int.md)\ ) `🔗`

Moves a tab from `from` to `to`.


----



|void| **remove_tab**\ (\ tab_idx\: [int](class_int.md)\ ) `🔗`

Removes the tab at index `tab_idx`.


----




Selects the first available tab with greater index than the currently selected. Returns `true` if tab selection changed.


----




Selects the first available tab with lower index than the currently selected. Returns `true` if tab selection changed.


----



|void| **set_tab_button_icon**\ (\ tab_idx\: [int](class_int.md), icon\: [Texture2D](class_texture2d.md)\ ) `🔗`

Sets an `icon` for the button of the tab at index `tab_idx` (located to the right, before the close button), making it visible and clickable (See `tab_button_pressed`). Giving it a `null` value will hide the button.


----



|void| **set_tab_disabled**\ (\ tab_idx\: [int](class_int.md), disabled\: [bool](class_bool.md)\ ) `🔗`

If `disabled` is `true`, disables the tab at index `tab_idx`, making it non-interactable.


----



|void| **set_tab_hidden**\ (\ tab_idx\: [int](class_int.md), hidden\: [bool](class_bool.md)\ ) `🔗`

If `hidden` is `true`, hides the tab at index `tab_idx`, making it disappear from the tab area.


----



|void| **set_tab_icon**\ (\ tab_idx\: [int](class_int.md), icon\: [Texture2D](class_texture2d.md)\ ) `🔗`

Sets an `icon` for the tab at index `tab_idx`.


----



|void| **set_tab_icon_max_width**\ (\ tab_idx\: [int](class_int.md), width\: [int](class_int.md)\ ) `🔗`

Sets the maximum allowed width of the icon for the tab at index `tab_idx`. This limit is applied on top of the default size of the icon and on top of `icon_max_width`. The height is adjusted according to the icon's ratio.


----



|void| **set_tab_language**\ (\ tab_idx\: [int](class_int.md), language\: [String](class_string.md)\ ) `🔗`

Sets the language code of the title for the tab at index `tab_idx` to `language`. This is used for line-breaking and text shaping algorithms. If `language` is empty, the current locale is used.


----



|void| **set_tab_metadata**\ (\ tab_idx\: [int](class_int.md), metadata\: [Variant](class_variant.md)\ ) `🔗`

Sets the metadata value for the tab at index `tab_idx`, which can be retrieved later using `get_tab_metadata()`.


----



|void| **set_tab_text_direction**\ (\ tab_idx\: [int](class_int.md), direction\: [TextDirection](class_control.md)\ ) `🔗`

Sets tab title base writing direction.


----



|void| **set_tab_title**\ (\ tab_idx\: [int](class_int.md), title\: [String](class_string.md)\ ) `🔗`

Sets a `title` for the tab at index `tab_idx`.


----



|void| **set_tab_tooltip**\ (\ tab_idx\: [int](class_int.md), tooltip\: [String](class_string.md)\ ) `🔗`

Sets a `tooltip` for tab at index `tab_idx`.

**Note:** By default, if the `tooltip` is empty and the tab text is truncated (not all characters fit into the tab), the title will be displayed as a tooltip. To hide the tooltip, assign `" "` as the `tooltip` text.


----



## Theme Property Descriptions





Modulation color for the `drop_mark` icon.


----




Font color of disabled tabs.


----




Font color of the currently hovered tab. Does not apply to the selected tab.


----




The tint of text outline of the tab name.


----




Font color of the currently selected tab.


----




Font color of the other, unselected tabs.


----




Icon color of disabled tabs.


----




Icon color of the currently hovered tab. Does not apply to the selected tab.


----




Icon color of the currently selected tab.


----




Icon color of the other, unselected tabs.


----




The horizontal separation between the elements inside tabs.


----




During a drag-and-drop, this is how many milliseconds to wait before switching the tab.


----




The maximum allowed width of the tab's icon. This limit is applied on top of the default size of the icon, but before the value set with `set_tab_icon_max_width()`. The height is adjusted according to the icon's ratio.


----




The size of the tab text outline.

**Note:** If using a font with [FontFile.multichannel_signed_distance_field](class_fontfile.md) enabled, its [FontFile.msdf_pixel_range](class_fontfile.md) must be set to at least *twice* the value of `outline_size` for outline rendering to look correct. Otherwise, the outline may appear to be cut off earlier than intended.


----




The space between tabs in the tab bar.


----




The font used to draw tab names.


----




Font size of the tab names.


----




The icon for the close button (see `tab_close_display_policy`).


----




Icon for the left arrow button that appears when there are too many tabs to fit in the container width. When the button is disabled (i.e. the first tab is visible), it appears semi-transparent.


----




Icon for the left arrow button that appears when there are too many tabs to fit in the container width. Used when the button is being hovered with the cursor.


----




Icon shown to indicate where a dragged tab will be dropped (see `drag_to_rearrange_enabled`).


----




Icon for the right arrow button that appears when there are too many tabs to fit in the container width. When the button is disabled (i.e. the last tab is visible) it appears semi-transparent.


----




Icon for the right arrow button that appears when there are too many tabs to fit in the container width. Used when the button is being hovered with the cursor.


----




Background of the tab and close buttons when they're being hovered with the cursor.


----




Background of the tab and close buttons when it's being pressed.


----




The style of disabled tabs.


----






----




The style of the currently hovered tab. Does not apply to the selected tab.

**Note:** This style will be drawn with the same width as `tab_unselected` at minimum.


----




The style of the currently selected tab.


----




The style of the other, unselected tabs.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [TabContainer](class_tabcontainer.md) · [bool](class_bool.md) · [int](class_int.md) · [Texture2D](class_texture2d.md) · [String](class_string.md) · [Vector2](class_vector2.md) · [Variant](class_variant.md) · [Rect2](class_rect2.md) · [Color](class_color.md) · [Font](class_font.md) · [StyleBox](class_stylebox.md) · [FontFile](class_fontfile.md)
