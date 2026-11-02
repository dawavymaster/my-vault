---
title: "Godot 4.7 - ScrollContainer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_scrollcontainer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_scrollcontainer.rst) · [Unmodified local source](../../Source%20Files/classes/class_scrollcontainer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ScrollContainer


**Inherits:** [Container](class_container.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [EditorInspector](class_editorinspector.md)

A container used to provide scrollbars to a child control when needed.



## Description


A container used to provide a child control with scrollbars when needed. Scrollbars will automatically be drawn at the right (for vertical) or bottom (for horizontal) and will enable dragging to move the viewable Control (and its children) within the ScrollContainer. Scrollbars will also automatically resize the grabber based on the [Control.custom_minimum_size](class_control.md) of the Control relative to the ScrollContainer.



## Tutorials


- [Using Containers](../tutorials/ui/gui_containers.md)



## Properties




```text
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                    | clip_contents                                                                                      | ``true`` (overrides :ref:`Control<class_Control_property_clip_contents>`)           |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                    | :ref:`draw_focus_border<class_ScrollContainer_property_draw_focus_border>`                         | ``false``                                                                           |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                    | :ref:`follow_focus<class_ScrollContainer_property_follow_focus>`                                   | ``false``                                                                           |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`ScrollMode<enum_ScrollContainer_ScrollMode>`         | :ref:`horizontal_scroll_mode<class_ScrollContainer_property_horizontal_scroll_mode>`               | ``1``                                                                               |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                    | propagate_maximum_size                                                                             | ``false`` (overrides :ref:`Control<class_Control_property_propagate_maximum_size>`) |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                      | :ref:`scroll_deadzone<class_ScrollContainer_property_scroll_deadzone>`                             | ``0``                                                                               |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`ScrollHintMode<enum_ScrollContainer_ScrollHintMode>` | :ref:`scroll_hint_mode<class_ScrollContainer_property_scroll_hint_mode>`                           | ``0``                                                                               |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                      | :ref:`scroll_horizontal<class_ScrollContainer_property_scroll_horizontal>`                         | ``0``                                                                               |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                    | :ref:`scroll_horizontal_by_default<class_ScrollContainer_property_scroll_horizontal_by_default>`   | ``false``                                                                           |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                  | :ref:`scroll_horizontal_custom_step<class_ScrollContainer_property_scroll_horizontal_custom_step>` | ``-1.0``                                                                            |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                      | :ref:`scroll_vertical<class_ScrollContainer_property_scroll_vertical>`                             | ``0``                                                                               |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                                  | :ref:`scroll_vertical_custom_step<class_ScrollContainer_property_scroll_vertical_custom_step>`     | ``-1.0``                                                                            |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                    | :ref:`tile_scroll_hint<class_ScrollContainer_property_tile_scroll_hint>`                           | ``false``                                                                           |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`ScrollMode<enum_ScrollContainer_ScrollMode>`         | :ref:`vertical_scroll_mode<class_ScrollContainer_property_vertical_scroll_mode>`                   | ``1``                                                                               |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------+-------------------------------------------------------------------------------------+
```




## Methods




```text
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------+
| |void|                              | :ref:`ensure_control_visible<class_ScrollContainer_method_ensure_control_visible>`\ (\ control\: :ref:`Control<class_Control>`\ ) |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------+
| :ref:`HScrollBar<class_HScrollBar>` | :ref:`get_h_scroll_bar<class_ScrollContainer_method_get_h_scroll_bar>`\ (\ )                                                      |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------+
| :ref:`VScrollBar<class_VScrollBar>` | :ref:`get_v_scroll_bar<class_ScrollContainer_method_get_v_scroll_bar>`\ (\ )                                                      |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------+
```




## Theme Properties




```text
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`         | :ref:`scroll_hint_horizontal_color<class_ScrollContainer_theme_color_scroll_hint_horizontal_color>` | ``Color(0, 0, 0, 1)`` |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`         | :ref:`scroll_hint_vertical_color<class_ScrollContainer_theme_color_scroll_hint_vertical_color>`     | ``Color(0, 0, 0, 1)`` |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`             | :ref:`scrollbar_h_separation<class_ScrollContainer_theme_constant_scrollbar_h_separation>`          | ``0``                 |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`             | :ref:`scrollbar_v_separation<class_ScrollContainer_theme_constant_scrollbar_v_separation>`          | ``0``                 |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`scroll_hint_horizontal<class_ScrollContainer_theme_icon_scroll_hint_horizontal>`              |                       |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`scroll_hint_vertical<class_ScrollContainer_theme_icon_scroll_hint_vertical>`                  |                       |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`focus<class_ScrollContainer_theme_style_focus>`                                               |                       |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`panel<class_ScrollContainer_theme_style_panel>`                                               |                       |
+-----------------------------------+-----------------------------------------------------------------------------------------------------+-----------------------+
```



----



## Signals




**scroll_ended**\ (\ ) `🔗`

Emitted when scrolling stops when dragging the scrollable area *with a touch event*. This signal is *not* emitted when scrolling by dragging the scrollbar, scrolling with the mouse wheel or scrolling with keyboard/gamepad events.

**Note:** This signal is only emitted on Android or iOS, or on desktop/web platforms when [ProjectSettings.input_devices/pointing/emulate_touch_from_mouse](class_projectsettings.md) is enabled.


----



**scroll_started**\ (\ ) `🔗`

Emitted when scrolling starts when dragging the scrollable area *with a touch event*. This signal is *not* emitted when scrolling by dragging the scrollbar, scrolling with the mouse wheel or scrolling with keyboard/gamepad events.

**Note:** This signal is only emitted on Android or iOS, or on desktop/web platforms when [ProjectSettings.input_devices/pointing/emulate_touch_from_mouse](class_projectsettings.md) is enabled.


----



## Enumerations




enum **ScrollMode**: `🔗`




Scrolling disabled, scrollbar will be invisible.




Scrolling enabled, scrollbar will be visible only if necessary, i.e. container's content is bigger than the container.




Scrolling enabled, scrollbar will be always visible.




Scrolling enabled, scrollbar will be hidden.




Combines `SCROLL_MODE_AUTO` and `SCROLL_MODE_SHOW_ALWAYS`. The scrollbar is only visible if necessary, but the content size is adjusted as if it was always visible. It's useful for ensuring that content size stays the same regardless if the scrollbar is visible.




Behaves like `SCROLL_MODE_AUTO`, but makes the **ScrollContainer** report a minimum size based on its content (limited by [Control.custom_maximum_size](class_control.md) when set on the corresponding axis). This allows it to grow first and only start scrolling once constrained.


----



enum **ScrollHintMode**: `🔗`




Scroll hints will never be shown.




Scroll hints will be shown at the top and bottom (if vertical), or left and right (if horizontal).




Scroll hints will be shown at the top (if vertical), or the left (if horizontal).




Scroll hints will be shown at the bottom (if horizontal), or the right (if horizontal).


----



## Property Descriptions






- |void| **set_draw_focus_border**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_draw_focus_border**\ (\ )

If `true`, `focus` is drawn when the ScrollContainer or one of its descendant nodes is focused.


----





- |void| **set_follow_focus**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_following_focus**\ (\ )

If `true`, the ScrollContainer will automatically scroll to focused children (including indirect children) to make sure they are fully visible.


----





- |void| **set_horizontal_scroll_mode**\ (\ value\: `ScrollMode`\ )
- `ScrollMode` **get_horizontal_scroll_mode**\ (\ )

Controls whether horizontal scrollbar can be used and when it should be visible.


----





- |void| **set_deadzone**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_deadzone**\ (\ )

Deadzone for touch scrolling. Lower deadzone makes the scrolling more sensitive.


----





- |void| **set_scroll_hint_mode**\ (\ value\: `ScrollHintMode`\ )
- `ScrollHintMode` **get_scroll_hint_mode**\ (\ )

The way which scroll hints (indicators that show that the content can still be scrolled in a certain direction) will be shown.

**Note:** Hints won't be shown if the content can be scrolled both vertically and horizontally.


----





- |void| **set_h_scroll**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_h_scroll**\ (\ )

The current horizontal scroll value.

**Note:** If you are setting this value in the [Node._ready()](class_node.md) function or earlier, it needs to be wrapped with [Object.set_deferred()](class_object.md), since scroll bar's [Range.max_value](class_range.md) is not initialized yet.


```text
func _ready():
    set_deferred("scroll_horizontal", 600)
```


----





- |void| **set_scroll_horizontal_by_default**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_scroll_horizontal_by_default**\ (\ )

If `true`, the mouse wheel scrolls the view horizontally, and holding `Shift` scrolls vertically.

If `false` (default), the mouse wheel scrolls the view vertically, and holding `Shift` scrolls horizontally.


----





- |void| **set_horizontal_custom_step**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_horizontal_custom_step**\ (\ )

Overrides the [ScrollBar.custom_step](class_scrollbar.md) used when clicking the internal scroll bar's horizontal increment and decrement buttons or when using arrow keys when the [ScrollBar](class_scrollbar.md) is focused.


----





- |void| **set_v_scroll**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_v_scroll**\ (\ )

The current vertical scroll value.

**Note:** Setting it early needs to be deferred, just like in `scroll_horizontal`.


```text
func _ready():
    set_deferred("scroll_vertical", 600)
```


----





- |void| **set_vertical_custom_step**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_vertical_custom_step**\ (\ )

Overrides the [ScrollBar.custom_step](class_scrollbar.md) used when clicking the internal scroll bar's vertical increment and decrement buttons or when using arrow keys when the [ScrollBar](class_scrollbar.md) is focused.


----





- |void| **set_tile_scroll_hint**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_scroll_hint_tiled**\ (\ )

If `true`, the scroll hint texture will be tiled instead of stretched. See `scroll_hint_mode`.


----





- |void| **set_vertical_scroll_mode**\ (\ value\: `ScrollMode`\ )
- `ScrollMode` **get_vertical_scroll_mode**\ (\ )

Controls whether vertical scrollbar can be used and when it should be visible.


----



## Method Descriptions




|void| **ensure_control_visible**\ (\ control\: [Control](class_control.md)\ ) `🔗`

Ensures the given `control` is visible (must be a direct or indirect child of the ScrollContainer). Used by `follow_focus`.

**Note:** This will not work on a node that was just added during the same frame. If you want to scroll to a newly added child, you must wait until the next frame using [SceneTree.process_frame](class_scenetree.md):


```text
add_child(child_node)
await get_tree().process_frame
ensure_control_visible(child_node)
```


----




Returns the horizontal scrollbar [HScrollBar](https://docs.godotengine.org/en/4.7/classes/class_hscrollbar.html) of this **ScrollContainer**.

**Warning:** This is a required internal node, removing and freeing it may cause a crash. If you wish to disable or hide a scrollbar, you can use `horizontal_scroll_mode`.


----




Returns the vertical scrollbar [VScrollBar](https://docs.godotengine.org/en/4.7/classes/class_vscrollbar.html) of this **ScrollContainer**.

**Warning:** This is a required internal node, removing and freeing it may cause a crash. If you wish to disable or hide a scrollbar, you can use `vertical_scroll_mode`.


----



## Theme Property Descriptions







----






----




The space between the ScrollContainer's vertical scroll bar and its content, in pixels. No space will be added when the content's minimum size is larger than the ScrollContainer's size.


----




The space between the ScrollContainer's horizontal scroll bar and its content, in pixels. No space will be added when the content's minimum size is larger than the ScrollContainer's size.


----




The indicator that will be shown when the content can still be scrolled horizontally. See `scroll_hint_mode`.


----




The indicator that will be shown when the content can still be scrolled vertically. See `scroll_hint_mode`.


----




The focus border [StyleBox](class_stylebox.md) of the **ScrollContainer**. Only used if `draw_focus_border` is `true`.


----




The background [StyleBox](class_stylebox.md) of the **ScrollContainer**.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Container](class_container.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [EditorInspector](class_editorinspector.md) · [bool](class_bool.md) · [int](class_int.md) · [float](class_float.md) · [Color](class_color.md) · [Texture2D](class_texture2d.md) · [StyleBox](class_stylebox.md) · [ProjectSettings](class_projectsettings.md) · [Range](class_range.md) · [ScrollBar](class_scrollbar.md) · [SceneTree](class_scenetree.md) · [Using Containers](../tutorials/ui/gui_containers.md)
