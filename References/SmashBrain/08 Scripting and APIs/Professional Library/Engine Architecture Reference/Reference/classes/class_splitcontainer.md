---
title: "Godot 4.7 - SplitContainer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_splitcontainer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_splitcontainer.rst) · [Unmodified local source](../../Source%20Files/classes/class_splitcontainer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SplitContainer


**Inherits:** [Container](class_container.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [HSplitContainer](https://docs.godotengine.org/en/4.7/classes/class_hsplitcontainer.html), [VSplitContainer](https://docs.godotengine.org/en/4.7/classes/class_vsplitcontainer.html)

A container that arranges child controls horizontally or vertically and provides grabbers for adjusting the split ratios between them.



## Description


A container that arranges child controls horizontally or vertically and creates grabbers between them. The grabbers can be dragged around to change the size relations between the child controls.



## Tutorials


- [Using Containers](../tutorials/ui/gui_containers.md)



## Properties




```text
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                         | :ref:`collapsed<class_SplitContainer_property_collapsed>`                                         | ``false``               |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                         | :ref:`drag_area_highlight_in_editor<class_SplitContainer_property_drag_area_highlight_in_editor>` | ``false``               |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`int<class_int>`                                           | :ref:`drag_area_margin_begin<class_SplitContainer_property_drag_area_margin_begin>`               | ``0``                   |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`int<class_int>`                                           | :ref:`drag_area_margin_end<class_SplitContainer_property_drag_area_margin_end>`                   | ``0``                   |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`int<class_int>`                                           | :ref:`drag_area_offset<class_SplitContainer_property_drag_area_offset>`                           | ``0``                   |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                         | :ref:`drag_nested_intersections<class_SplitContainer_property_drag_nested_intersections>`         | ``false``               |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`DraggerVisibility<enum_SplitContainer_DraggerVisibility>` | :ref:`dragger_visibility<class_SplitContainer_property_dragger_visibility>`                       | ``0``                   |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                         | :ref:`dragging_enabled<class_SplitContainer_property_dragging_enabled>`                           | ``true``                |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`int<class_int>`                                           | :ref:`split_offset<class_SplitContainer_property_split_offset>`                                   | ``0``                   |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`PackedInt32Array<class_PackedInt32Array>`                 | :ref:`split_offsets<class_SplitContainer_property_split_offsets>`                                 | ``PackedInt32Array(0)`` |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                         | :ref:`touch_dragger_enabled<class_SplitContainer_property_touch_dragger_enabled>`                 | ``false``               |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                                         | :ref:`vertical<class_SplitContainer_property_vertical>`                                           | ``false``               |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------+-------------------------+
```




## Methods




```text
+------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------+
| |void|                                                     | :ref:`clamp_split_offset<class_SplitContainer_method_clamp_split_offset>`\ (\ priority_index\: :ref:`int<class_int>` = 0\ ) |
+------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------+
| :ref:`Control<class_Control>`                              | :ref:`get_drag_area_control<class_SplitContainer_method_get_drag_area_control>`\ (\ )                                       |
+------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Control<class_Control>`\] | :ref:`get_drag_area_controls<class_SplitContainer_method_get_drag_area_controls>`\ (\ )                                     |
+------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------+
```




## Theme Properties




```text
+-----------------------------------+--------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Color<class_Color>`         | :ref:`touch_dragger_color<class_SplitContainer_theme_color_touch_dragger_color>`                 | ``Color(1, 1, 1, 0.3)`` |
+-----------------------------------+--------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Color<class_Color>`         | :ref:`touch_dragger_hover_color<class_SplitContainer_theme_color_touch_dragger_hover_color>`     | ``Color(1, 1, 1, 0.6)`` |
+-----------------------------------+--------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Color<class_Color>`         | :ref:`touch_dragger_pressed_color<class_SplitContainer_theme_color_touch_dragger_pressed_color>` | ``Color(1, 1, 1, 1)``   |
+-----------------------------------+--------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`int<class_int>`             | :ref:`autohide<class_SplitContainer_theme_constant_autohide>`                                    | ``1``                   |
+-----------------------------------+--------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`int<class_int>`             | :ref:`minimum_grab_thickness<class_SplitContainer_theme_constant_minimum_grab_thickness>`        | ``6``                   |
+-----------------------------------+--------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`int<class_int>`             | :ref:`separation<class_SplitContainer_theme_constant_separation>`                                | ``12``                  |
+-----------------------------------+--------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`grabber<class_SplitContainer_theme_icon_grabber>`                                          |                         |
+-----------------------------------+--------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`h_grabber<class_SplitContainer_theme_icon_h_grabber>`                                      |                         |
+-----------------------------------+--------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`h_touch_dragger<class_SplitContainer_theme_icon_h_touch_dragger>`                          |                         |
+-----------------------------------+--------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`touch_dragger<class_SplitContainer_theme_icon_touch_dragger>`                              |                         |
+-----------------------------------+--------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`v_grabber<class_SplitContainer_theme_icon_v_grabber>`                                      |                         |
+-----------------------------------+--------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`v_touch_dragger<class_SplitContainer_theme_icon_v_touch_dragger>`                          |                         |
+-----------------------------------+--------------------------------------------------------------------------------------------------+-------------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`split_bar_background<class_SplitContainer_theme_style_split_bar_background>`               |                         |
+-----------------------------------+--------------------------------------------------------------------------------------------------+-------------------------+
```



----



## Signals




**drag_ended**\ (\ ) `🔗`

Emitted when the user ends dragging.


----



**drag_started**\ (\ ) `🔗`

Emitted when the user starts dragging.


----



**dragged**\ (\ offset\: [int](class_int.md)\ ) `🔗`

Emitted when any dragger is dragged by user.


----



## Enumerations




enum **DraggerVisibility**: `🔗`




The split dragger icon is always visible when `autohide` is `false`, otherwise visible only when the cursor hovers it.

The size of the grabber icon determines the minimum `separation`.

The dragger icon is automatically hidden if the length of the grabber icon is longer than the split bar.




The split dragger icon is never visible regardless of the value of `autohide`.

The size of the grabber icon determines the minimum `separation`.




The split dragger icon is not visible, and the split bar is collapsed to zero thickness.


----



## Property Descriptions






- |void| **set_collapsed**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_collapsed**\ (\ )

If `true`, the draggers will be disabled and the children will be sized as if all `split_offsets` were `0`.


----





- |void| **set_drag_area_highlight_in_editor**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_drag_area_highlight_in_editor_enabled**\ (\ )

Highlights the drag area [Rect2](class_rect2.md) so you can see where it is during development. The drag area is gold if `dragging_enabled` is `true`, and red if `false`.


----





- |void| **set_drag_area_margin_begin**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_drag_area_margin_begin**\ (\ )

Reduces the size of the drag area and split bar `split_bar_background` at the beginning of the container.


----





- |void| **set_drag_area_margin_end**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_drag_area_margin_end**\ (\ )

Reduces the size of the drag area and split bar `split_bar_background` at the end of the container.


----





- |void| **set_drag_area_offset**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_drag_area_offset**\ (\ )

Shifts the drag area in the axis of the container to prevent the drag area from overlapping the [ScrollBar](class_scrollbar.md) or other selectable [Control](class_control.md) of a child node.


----





- |void| **set_drag_nested_intersections**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_dragging_nested_intersections**\ (\ )

Adds extra draggers at the intersection of the draggers of two SplitContainers to allow dragging both at once. This must be set to `true` for both SplitContainers, and one needs to be a descendant of the other. They also must be orthogonal (their `vertical` are different) and the descendant must be next to at least one of the ancestor's draggers (within `minimum_grab_thickness`).


----





- |void| **set_dragger_visibility**\ (\ value\: `DraggerVisibility`\ )
- `DraggerVisibility` **get_dragger_visibility**\ (\ )

Determines the dragger's visibility. This property does not determine whether dragging is enabled or not. Use `dragging_enabled` for that.


----





- |void| **set_dragging_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_dragging_enabled**\ (\ )

Enables or disables split dragging.


----





- |void| **set_split_offset**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_split_offset**\ (\ )

**Deprecated:** Use `split_offsets` instead. The first element of the array is the split offset between the first two children.

The first element of `split_offsets`.


----





- |void| **set_split_offsets**\ (\ value\: [PackedInt32Array](class_packedint32array.md)\ )
- [PackedInt32Array](class_packedint32array.md) **get_split_offsets**\ (\ )

Offsets for each dragger in pixels. Each one is the offset of the split between the [Control](class_control.md) nodes before and after the dragger, with `0` being the default position. The default position is based on the [Control](class_control.md) nodes expand flags and minimum sizes. See [Control.size_flags_horizontal](class_control.md), [Control.size_flags_vertical](class_control.md), and [Control.size_flags_stretch_ratio](class_control.md).

If none of the [Control](class_control.md) nodes before the dragger are expanded, the default position will be at the start of the **SplitContainer**. If none of the [Control](class_control.md) nodes after the dragger are expanded, the default position will be at the end of the **SplitContainer**. If the dragger is in between expanded [Control](class_control.md) nodes, the default position will be in the middle, based on the [Control.size_flags_stretch_ratio](class_control.md)\ s and minimum sizes.

**Note:** If the split offsets cause [Control](class_control.md) nodes to overlap, the first split will take priority when resolving the positions.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedInt32Array](class_packedint32array.md) for more details.


----





- |void| **set_touch_dragger_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_touch_dragger_enabled**\ (\ )

If `true`, a touch-friendly drag handle will be enabled for better usability on smaller screens. Unlike the standard grabber, this drag handle overlaps the **SplitContainer**'s children and does not affect their minimum separation. The standard grabber will no longer be drawn when this option is enabled.


----





- |void| **set_vertical**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_vertical**\ (\ )

If `true`, the **SplitContainer** will arrange its children vertically, rather than horizontally.

Can't be changed when using [HSplitContainer](https://docs.godotengine.org/en/4.7/classes/class_hsplitcontainer.html) and [VSplitContainer](https://docs.godotengine.org/en/4.7/classes/class_vsplitcontainer.html).


----



## Method Descriptions




|void| **clamp_split_offset**\ (\ priority_index\: [int](class_int.md) = 0\ ) `🔗`

Clamps the `split_offsets` values to ensure they are within valid ranges and do not overlap with each other. When overlaps occur, this method prioritizes one split offset (at index `priority_index`) by clamping any overlapping split offsets to it.


----




**Deprecated:** Use the first element of `get_drag_area_controls()` instead.

Returns the drag area [Control](class_control.md). For example, you can move a pre-configured button into the drag area [Control](class_control.md) so that it rides along with the split bar. Try setting the [Button](class_button.md) anchors to `center` prior to the `reparent()` call.


```text
$BarnacleButton.reparent($SplitContainer.get_drag_area_control())
```

**Note:** The drag area [Control](class_control.md) is drawn over the **SplitContainer**'s children, so [CanvasItem](class_canvasitem.md) draw objects called from the [Control](class_control.md) and children added to the [Control](class_control.md) will also appear over the **SplitContainer**'s children. Try setting [Control.mouse_filter](class_control.md) of custom children to [Control.MOUSE_FILTER_IGNORE](class_control.md) to prevent blocking the mouse from dragging if desired.

**Warning:** This is a required internal node, removing and freeing it may cause a crash.


----




Returns an [Array](class_array.md) of the drag area [Control](class_control.md)\ s. These are the interactable [Control](class_control.md) nodes between each child. For example, this can be used to add a pre-configured button to a drag area [Control](class_control.md) so that it rides along with the split bar. Try setting the [Button](class_button.md) anchors to `center` prior to the [Node.reparent()](class_node.md) call.


```text
$BarnacleButton.reparent($SplitContainer.get_drag_area_controls()[0])
```

**Note:** The drag area [Control](class_control.md)\ s are drawn over the **SplitContainer**'s children, so [CanvasItem](class_canvasitem.md) draw objects called from a drag area and children added to it will also appear over the **SplitContainer**'s children. Try setting [Control.mouse_filter](class_control.md) of custom children to [Control.MOUSE_FILTER_IGNORE](class_control.md) to prevent blocking the mouse from dragging if desired.

**Warning:** These are required internal nodes, removing or freeing them may cause a crash.


----



## Theme Property Descriptions





The color of the touch dragger.


----




The color of the touch dragger when hovered.


----




The color of the touch dragger when pressed.


----




Boolean value. If `1` (`true`), the grabbers will hide automatically when they aren't under the cursor. If `0` (`false`), the grabbers are always visible. The `dragger_visibility` must be `DRAGGER_VISIBLE`.


----




The minimum thickness of the area users can click on to grab a split bar. This ensures that the split bar can still be dragged if `separation` or `h_grabber` / `v_grabber`'s size is too narrow to easily select.


----




The split bar thickness, i.e., the gap between each child of the container. This is overridden by the size of the grabber icon if `dragger_visibility` is set to `DRAGGER_VISIBLE`, or `DRAGGER_HIDDEN`, and `separation` is smaller than the size of the grabber icon in the same axis.

**Note:** To obtain `separation` values less than the size of the grabber icon, for example a `1 px` hairline, set `h_grabber` or `v_grabber` to a new [ImageTexture](class_imagetexture.md), which effectively sets the grabber icon size to `0 px`.


----




The icon used for the grabbers drawn in the separations. This is only used in [HSplitContainer](https://docs.godotengine.org/en/4.7/classes/class_hsplitcontainer.html) and [VSplitContainer](https://docs.godotengine.org/en/4.7/classes/class_vsplitcontainer.html). For **SplitContainer**, see `h_grabber` and `v_grabber` instead.


----




The icon used for the grabbers drawn in the separations when `vertical` is `false`.


----




The icon used for the drag handle when `touch_dragger_enabled` is `true` and `vertical` is `false`.


----




The icon used for the drag handle when `touch_dragger_enabled` is `true`. This is only used in [HSplitContainer](https://docs.godotengine.org/en/4.7/classes/class_hsplitcontainer.html) and [VSplitContainer](https://docs.godotengine.org/en/4.7/classes/class_vsplitcontainer.html). For **SplitContainer**, see `h_touch_dragger` and `v_touch_dragger` instead.


----




The icon used for the grabbers drawn in the separations when `vertical` is `true`.


----




The icon used for the drag handle when `touch_dragger_enabled` is `true` and `vertical` is `true`.


----




Determines the background of the split bar if its thickness is greater than zero.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Container](class_container.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [bool](class_bool.md) · [int](class_int.md) · [PackedInt32Array](class_packedint32array.md) · [Array](class_array.md) · [Color](class_color.md) · [Texture2D](class_texture2d.md) · [StyleBox](class_stylebox.md) · [Rect2](class_rect2.md) · [ScrollBar](class_scrollbar.md) · [Button](class_button.md) · [ImageTexture](class_imagetexture.md) · [Using Containers](../tutorials/ui/gui_containers.md)
