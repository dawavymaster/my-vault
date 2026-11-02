---
title: "Godot 4.7 - TabContainer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_tabcontainer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_tabcontainer.rst) · [Unmodified local source](../../Source%20Files/classes/class_tabcontainer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# TabContainer


**Inherits:** [Container](class_container.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A container that creates a tab for each child control, displaying only the active tab's control.



## Description


Arranges child controls into a tabbed view, creating a tab for each one. The active tab's corresponding control is made visible, while all other child controls are hidden. Ignores non-control children.

**Note:** The drawing of the clickable tabs is handled by this node; [TabBar](class_tabbar.md) is not needed.



## Tutorials


- [Using Containers](../tutorials/ui/gui_containers.md)



## Properties




```text
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                           | :ref:`all_tabs_in_front<class_TabContainer_property_all_tabs_in_front>`                       |           |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                           | :ref:`clip_tabs<class_TabContainer_property_clip_tabs>`                                       | ``true``  |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                             | :ref:`current_tab<class_TabContainer_property_current_tab>`                                   | ``-1``    |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                           | :ref:`deselect_enabled<class_TabContainer_property_deselect_enabled>`                         | ``false`` |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                           | :ref:`drag_to_rearrange_enabled<class_TabContainer_property_drag_to_rearrange_enabled>`       | ``false`` |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                           | :ref:`switch_on_drag_hover<class_TabContainer_property_switch_on_drag_hover>`                 | ``true``  |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`AlignmentMode<enum_TabBar_AlignmentMode>`   | :ref:`tab_alignment<class_TabContainer_property_tab_alignment>`                               | ``0``     |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`FocusMode<enum_Control_FocusMode>`          | :ref:`tab_focus_mode<class_TabContainer_property_tab_focus_mode>`                             | ``2``     |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                           | :ref:`tab_{index}/disabled<class_TabContainer_property_tab_{index}/disabled>`                 | ``false`` |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                           | :ref:`tab_{index}/hidden<class_TabContainer_property_tab_{index}/hidden>`                     | ``false`` |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`Texture2D<class_Texture2D>`                 | :ref:`tab_{index}/icon<class_TabContainer_property_tab_{index}/icon>`                         |           |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`String<class_String>`                       | :ref:`tab_{index}/title<class_TabContainer_property_tab_{index}/title>`                       | ``""``    |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`TabPosition<enum_TabContainer_TabPosition>` | :ref:`tabs_position<class_TabContainer_property_tabs_position>`                               | ``0``     |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                             | :ref:`tabs_rearrange_group<class_TabContainer_property_tabs_rearrange_group>`                 | ``-1``    |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                           | :ref:`tabs_visible<class_TabContainer_property_tabs_visible>`                                 | ``true``  |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                           | :ref:`use_hidden_tabs_for_min_size<class_TabContainer_property_use_hidden_tabs_for_min_size>` | ``false`` |
+---------------------------------------------------+-----------------------------------------------------------------------------------------------+-----------+
```




## Methods




```text
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Control<class_Control>`     | :ref:`get_current_tab_control<class_TabContainer_method_get_current_tab_control>`\ (\ ) |const|                                                            |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Popup<class_Popup>`         | :ref:`get_popup<class_TabContainer_method_get_popup>`\ (\ ) |const|                                                                                        |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`             | :ref:`get_previous_tab<class_TabContainer_method_get_previous_tab>`\ (\ ) |const|                                                                          |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TabBar<class_TabBar>`       | :ref:`get_tab_bar<class_TabContainer_method_get_tab_bar>`\ (\ ) |const|                                                                                    |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`get_tab_button_icon<class_TabContainer_method_get_tab_button_icon>`\ (\ tab_idx\: :ref:`int<class_int>`\ ) |const|                                   |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Control<class_Control>`     | :ref:`get_tab_control<class_TabContainer_method_get_tab_control>`\ (\ tab_idx\: :ref:`int<class_int>`\ ) |const|                                           |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`             | :ref:`get_tab_count<class_TabContainer_method_get_tab_count>`\ (\ ) |const|                                                                                |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`get_tab_icon<class_TabContainer_method_get_tab_icon>`\ (\ tab_idx\: :ref:`int<class_int>`\ ) |const|                                                 |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`             | :ref:`get_tab_icon_max_width<class_TabContainer_method_get_tab_icon_max_width>`\ (\ tab_idx\: :ref:`int<class_int>`\ ) |const|                             |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`             | :ref:`get_tab_idx_at_point<class_TabContainer_method_get_tab_idx_at_point>`\ (\ point\: :ref:`Vector2<class_Vector2>`\ ) |const|                           |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`             | :ref:`get_tab_idx_from_control<class_TabContainer_method_get_tab_idx_from_control>`\ (\ control\: :ref:`Control<class_Control>`\ ) |const|                 |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`     | :ref:`get_tab_metadata<class_TabContainer_method_get_tab_metadata>`\ (\ tab_idx\: :ref:`int<class_int>`\ ) |const|                                         |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`       | :ref:`get_tab_title<class_TabContainer_method_get_tab_title>`\ (\ tab_idx\: :ref:`int<class_int>`\ ) |const|                                               |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`       | :ref:`get_tab_tooltip<class_TabContainer_method_get_tab_tooltip>`\ (\ tab_idx\: :ref:`int<class_int>`\ ) |const|                                           |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`           | :ref:`is_tab_disabled<class_TabContainer_method_is_tab_disabled>`\ (\ tab_idx\: :ref:`int<class_int>`\ ) |const|                                           |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`           | :ref:`is_tab_hidden<class_TabContainer_method_is_tab_hidden>`\ (\ tab_idx\: :ref:`int<class_int>`\ ) |const|                                               |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`           | :ref:`select_next_available<class_TabContainer_method_select_next_available>`\ (\ )                                                                        |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`           | :ref:`select_previous_available<class_TabContainer_method_select_previous_available>`\ (\ )                                                                |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_popup<class_TabContainer_method_set_popup>`\ (\ popup\: :ref:`Node<class_Node>`\ )                                                               |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_tab_button_icon<class_TabContainer_method_set_tab_button_icon>`\ (\ tab_idx\: :ref:`int<class_int>`, icon\: :ref:`Texture2D<class_Texture2D>`\ ) |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_tab_disabled<class_TabContainer_method_set_tab_disabled>`\ (\ tab_idx\: :ref:`int<class_int>`, disabled\: :ref:`bool<class_bool>`\ )             |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_tab_hidden<class_TabContainer_method_set_tab_hidden>`\ (\ tab_idx\: :ref:`int<class_int>`, hidden\: :ref:`bool<class_bool>`\ )                   |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_tab_icon<class_TabContainer_method_set_tab_icon>`\ (\ tab_idx\: :ref:`int<class_int>`, icon\: :ref:`Texture2D<class_Texture2D>`\ )               |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_tab_icon_max_width<class_TabContainer_method_set_tab_icon_max_width>`\ (\ tab_idx\: :ref:`int<class_int>`, width\: :ref:`int<class_int>`\ )      |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_tab_metadata<class_TabContainer_method_set_tab_metadata>`\ (\ tab_idx\: :ref:`int<class_int>`, metadata\: :ref:`Variant<class_Variant>`\ )       |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_tab_title<class_TabContainer_method_set_tab_title>`\ (\ tab_idx\: :ref:`int<class_int>`, title\: :ref:`String<class_String>`\ )                  |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`set_tab_tooltip<class_TabContainer_method_set_tab_tooltip>`\ (\ tab_idx\: :ref:`int<class_int>`, tooltip\: :ref:`String<class_String>`\ )            |
+-----------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
```




## Theme Properties




```text
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`drop_mark_color<class_TabContainer_theme_color_drop_mark_color>`             | ``Color(1, 1, 1, 1)``               |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_disabled_color<class_TabContainer_theme_color_font_disabled_color>`     | ``Color(0.875, 0.875, 0.875, 0.5)`` |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_hovered_color<class_TabContainer_theme_color_font_hovered_color>`       | ``Color(0.95, 0.95, 0.95, 1)``      |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_outline_color<class_TabContainer_theme_color_font_outline_color>`       | ``Color(0, 0, 0, 1)``               |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_selected_color<class_TabContainer_theme_color_font_selected_color>`     | ``Color(0.95, 0.95, 0.95, 1)``      |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`font_unselected_color<class_TabContainer_theme_color_font_unselected_color>` | ``Color(0.7, 0.7, 0.7, 1)``         |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`icon_disabled_color<class_TabContainer_theme_color_icon_disabled_color>`     | ``Color(1, 1, 1, 1)``               |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`icon_hovered_color<class_TabContainer_theme_color_icon_hovered_color>`       | ``Color(1, 1, 1, 1)``               |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`icon_selected_color<class_TabContainer_theme_color_icon_selected_color>`     | ``Color(1, 1, 1, 1)``               |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Color<class_Color>`         | :ref:`icon_unselected_color<class_TabContainer_theme_color_icon_unselected_color>` | ``Color(1, 1, 1, 1)``               |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`icon_max_width<class_TabContainer_theme_constant_icon_max_width>`            | ``0``                               |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`icon_separation<class_TabContainer_theme_constant_icon_separation>`          | ``4``                               |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`outline_size<class_TabContainer_theme_constant_outline_size>`                | ``0``                               |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`side_margin<class_TabContainer_theme_constant_side_margin>`                  | ``8``                               |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`tab_separation<class_TabContainer_theme_constant_tab_separation>`            | ``0``                               |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Font<class_Font>`           | :ref:`font<class_TabContainer_theme_font_font>`                                    |                                     |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`int<class_int>`             | :ref:`font_size<class_TabContainer_theme_font_size_font_size>`                     |                                     |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`decrement<class_TabContainer_theme_icon_decrement>`                          |                                     |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`decrement_highlight<class_TabContainer_theme_icon_decrement_highlight>`      |                                     |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`drop_mark<class_TabContainer_theme_icon_drop_mark>`                          |                                     |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`increment<class_TabContainer_theme_icon_increment>`                          |                                     |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`increment_highlight<class_TabContainer_theme_icon_increment_highlight>`      |                                     |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`menu<class_TabContainer_theme_icon_menu>`                                    |                                     |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`menu_highlight<class_TabContainer_theme_icon_menu_highlight>`                |                                     |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`panel<class_TabContainer_theme_style_panel>`                                 |                                     |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`tab_disabled<class_TabContainer_theme_style_tab_disabled>`                   |                                     |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`tab_focus<class_TabContainer_theme_style_tab_focus>`                         |                                     |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`tab_hovered<class_TabContainer_theme_style_tab_hovered>`                     |                                     |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`tab_selected<class_TabContainer_theme_style_tab_selected>`                   |                                     |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`tab_unselected<class_TabContainer_theme_style_tab_unselected>`               |                                     |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`tabbar_background<class_TabContainer_theme_style_tabbar_background>`         |                                     |
+-----------------------------------+------------------------------------------------------------------------------------+-------------------------------------+
```



----



## Signals




**active_tab_rearranged**\ (\ idx_to\: [int](class_int.md)\ ) `🔗`

Emitted when the active tab is rearranged via mouse drag. See `drag_to_rearrange_enabled`.


----



**pre_popup_pressed**\ (\ ) `🔗`

Emitted when the **TabContainer**'s [Popup](https://docs.godotengine.org/en/4.7/classes/class_popup.html) button is clicked. See `set_popup()` for details.


----



**tab_button_pressed**\ (\ tab\: [int](class_int.md)\ ) `🔗`

Emitted when the user clicks on the button icon on this tab.


----



**tab_changed**\ (\ tab\: [int](class_int.md)\ ) `🔗`

Emitted when switching to another tab.


----



**tab_clicked**\ (\ tab\: [int](class_int.md)\ ) `🔗`

Emitted when a tab is clicked, even if it is the current tab.


----



**tab_hovered**\ (\ tab\: [int](class_int.md)\ ) `🔗`

Emitted when a tab is hovered by the mouse.


----



**tab_selected**\ (\ tab\: [int](class_int.md)\ ) `🔗`

Emitted when a tab is selected via click, directional input, or script, even if it is the current tab.


----



## Enumerations




enum **TabPosition**: `🔗`




Places the tab bar at the top.




Places the tab bar at the bottom. The tab bar's [StyleBox](class_stylebox.md) will be flipped vertically.




Represents the size of the `TabPosition` enum.


----



## Property Descriptions






- |void| **set_all_tabs_in_front**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_all_tabs_in_front**\ (\ )

**Deprecated:** Due to internal changes this doesn't do anything anymore, as they're always in front.

This doesn't do anything.


----





- |void| **set_clip_tabs**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_clip_tabs**\ (\ )

If `true`, tabs overflowing this node's width will be hidden, displaying two navigation buttons instead. Otherwise, this node's minimum size is updated so that all tabs are visible.


----





- |void| **set_current_tab**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_current_tab**\ (\ )

The current tab index. When set, this index's [Control](class_control.md) node's `visible` property is set to `true` and all others are set to `false`.

A value of `-1` means that no tab is selected.


----





- |void| **set_deselect_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_deselect_enabled**\ (\ )

If `true`, all tabs can be deselected so that no tab is selected. Click on the `current_tab` to deselect it.

Only the tab header will be shown if no tabs are selected.


----





- |void| **set_drag_to_rearrange_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_drag_to_rearrange_enabled**\ (\ )

If `true`, tabs can be rearranged with mouse drag.


----





- |void| **set_switch_on_drag_hover**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_switch_on_drag_hover**\ (\ )

If `true`, hovering over a tab while dragging something will switch to that tab. Does not have effect when hovering another tab to rearrange.


----





- |void| **set_tab_alignment**\ (\ value\: [AlignmentMode](class_tabbar.md)\ )
- [AlignmentMode](class_tabbar.md) **get_tab_alignment**\ (\ )

The position at which tabs will be placed.


----





- |void| **set_tab_focus_mode**\ (\ value\: [FocusMode](class_control.md)\ )
- [FocusMode](class_control.md) **get_tab_focus_mode**\ (\ )

The focus access mode for the internal [TabBar](class_tabbar.md) node.


----




If `true`, the tab at `index` is disabled.

**Note:** `index` is a value in the `0 .. get_tab_count() - 1` range.


----




If `true`, the tab at `index` is hidden.

**Note:** `index` is a value in the `0 .. get_tab_count() - 1` range.


----




The title text of the tab at `index`.

**Note:** `index` is a value in the `0 .. get_tab_count() - 1` range.


----




The tooltip text of the tab at `index`.

**Note:** `index` is a value in the `0 .. get_tab_count() - 1` range.


----





- |void| **set_tabs_position**\ (\ value\: `TabPosition`\ )
- `TabPosition` **get_tabs_position**\ (\ )

The horizontal alignment of the tabs.


----





- |void| **set_tabs_rearrange_group**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_tabs_rearrange_group**\ (\ )

**TabContainer**\ s with the same rearrange group ID will allow dragging the tabs between them. Enable drag with `drag_to_rearrange_enabled`.

Setting this to `-1` will disable rearranging between **TabContainer**\ s.


----





- |void| **set_tabs_visible**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **are_tabs_visible**\ (\ )

If `true`, tabs are visible. If `false`, tabs' content and titles are hidden.


----





- |void| **set_use_hidden_tabs_for_min_size**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_use_hidden_tabs_for_min_size**\ (\ )

If `true`, child [Control](class_control.md) nodes that are hidden have their minimum size take into account in the total, instead of only the currently visible one.


----



## Method Descriptions





Returns the child [Control](class_control.md) node located at the active tab index.


----




Returns the [Popup](https://docs.godotengine.org/en/4.7/classes/class_popup.html) node instance if one has been set already with `set_popup()`.

**Warning:** This is a required internal node, removing and freeing it may cause a crash. If you wish to hide it or any of its children, use their [Window.visible](class_window.md) property.


----




Returns the previously active tab index.


----




Returns the [TabBar](class_tabbar.md) contained in this container.

**Warning:** This is a required internal node, removing and freeing it or editing its tabs may cause a crash. If you wish to edit the tabs, use the methods provided in **TabContainer**.


----




Returns the button icon from the tab at index `tab_idx`.


----




Returns the [Control](class_control.md) node from the tab at index `tab_idx`.


----




Returns the number of tabs.


----




Returns the [Texture2D](class_texture2d.md) for the tab at index `tab_idx` or `null` if the tab has no [Texture2D](class_texture2d.md).


----




Returns the maximum allowed width of the icon for the tab at index `tab_idx`.


----




Returns the index of the tab at local coordinates `point`. Returns `-1` if the point is outside the control boundaries or if there's no tab at the queried position.


----




Returns the index of the tab tied to the given `control`. The control must be a child of the **TabContainer**.


----




Returns the metadata value set to the tab at index `tab_idx` using `set_tab_metadata()`. If no metadata was previously set, returns `null` by default.


----




Returns the title of the tab at index `tab_idx`. Tab titles default to the name of the indexed child node, but this can be overridden with `set_tab_title()`.


----




Returns the tooltip text of the tab at index `tab_idx`.


----




Returns `true` if the tab at index `tab_idx` is disabled.


----




Returns `true` if the tab at index `tab_idx` is hidden.


----




Selects the first available tab with greater index than the currently selected. Returns `true` if tab selection changed.


----




Selects the first available tab with lower index than the currently selected. Returns `true` if tab selection changed.


----



|void| **set_popup**\ (\ popup\: [Node](class_node.md)\ ) `🔗`

If set on a [Popup](https://docs.godotengine.org/en/4.7/classes/class_popup.html) node instance, a popup menu icon appears in the top-right corner of the **TabContainer** (setting it to `null` will make it go away). Clicking it will expand the [Popup](https://docs.godotengine.org/en/4.7/classes/class_popup.html) node.


----



|void| **set_tab_button_icon**\ (\ tab_idx\: [int](class_int.md), icon\: [Texture2D](class_texture2d.md)\ ) `🔗`

Sets the button icon from the tab at index `tab_idx`.


----



|void| **set_tab_disabled**\ (\ tab_idx\: [int](class_int.md), disabled\: [bool](class_bool.md)\ ) `🔗`

If `disabled` is `true`, disables the tab at index `tab_idx`, making it non-interactable.


----



|void| **set_tab_hidden**\ (\ tab_idx\: [int](class_int.md), hidden\: [bool](class_bool.md)\ ) `🔗`

If `hidden` is `true`, hides the tab at index `tab_idx`, making it disappear from the tab area.


----



|void| **set_tab_icon**\ (\ tab_idx\: [int](class_int.md), icon\: [Texture2D](class_texture2d.md)\ ) `🔗`

Sets an icon for the tab at index `tab_idx`.


----



|void| **set_tab_icon_max_width**\ (\ tab_idx\: [int](class_int.md), width\: [int](class_int.md)\ ) `🔗`

Sets the maximum allowed width of the icon for the tab at index `tab_idx`. This limit is applied on top of the default size of the icon and on top of `icon_max_width`. The height is adjusted according to the icon's ratio.


----



|void| **set_tab_metadata**\ (\ tab_idx\: [int](class_int.md), metadata\: [Variant](class_variant.md)\ ) `🔗`

Sets the metadata value for the tab at index `tab_idx`, which can be retrieved later using `get_tab_metadata()`.


----



|void| **set_tab_title**\ (\ tab_idx\: [int](class_int.md), title\: [String](class_string.md)\ ) `🔗`

Sets a custom title for the tab at index `tab_idx` (tab titles default to the name of the indexed child node). Set it back to the child's name to make the tab default to it again.


----



|void| **set_tab_tooltip**\ (\ tab_idx\: [int](class_int.md), tooltip\: [String](class_string.md)\ ) `🔗`

Sets a custom tooltip text for tab at index `tab_idx`.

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




The maximum allowed width of the tab's icon. This limit is applied on top of the default size of the icon, but before the value set with [TabBar.set_tab_icon_max_width()](class_tabbar.md). The height is adjusted according to the icon's ratio.


----




Space between tab's name and its icon.


----




The size of the tab text outline.

**Note:** If using a font with [FontFile.multichannel_signed_distance_field](class_fontfile.md) enabled, its [FontFile.msdf_pixel_range](class_fontfile.md) must be set to at least *twice* the value of `outline_size` for outline rendering to look correct. Otherwise, the outline may appear to be cut off earlier than intended.


----




The space at the left or right edges of the tab bar, accordingly with the current `tab_alignment`.

The margin is ignored with [TabBar.ALIGNMENT_RIGHT](class_tabbar.md) if the tabs are clipped (see `clip_tabs`) or a popup has been set (see `set_popup()`). The margin is always ignored with [TabBar.ALIGNMENT_CENTER](class_tabbar.md).


----




The space between tabs in the tab bar.


----




The font used to draw tab names.


----




Font size of the tab names.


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




The icon for the menu button (see `set_popup()`).


----




The icon for the menu button (see `set_popup()`) when it's being hovered with the cursor.


----




The style for the background fill.


----




The style of disabled tabs.


----






----




The style of the currently hovered tab.

**Note:** This style will be drawn with the same width as `tab_unselected` at minimum.


----




The style of the currently selected tab.


----




The style of the other, unselected tabs.


----




The style for the background fill of the [TabBar](class_tabbar.md) area.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Container](class_container.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [TabBar](class_tabbar.md) · [bool](class_bool.md) · [int](class_int.md) · [Texture2D](class_texture2d.md) · [String](class_string.md) · [Vector2](class_vector2.md) · [Variant](class_variant.md) · [Color](class_color.md) · [Font](class_font.md) · [StyleBox](class_stylebox.md) · [Window](class_window.md) · [FontFile](class_fontfile.md) · [Using Containers](../tutorials/ui/gui_containers.md)
