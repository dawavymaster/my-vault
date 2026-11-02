---
title: "Godot 4.7 - Camera2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_camera2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_camera2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_camera2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Camera2D


**Inherits:** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Camera node for 2D scenes.



## Description


Camera node for 2D scenes. It forces the screen (current layer) to scroll following this node. This makes it easier (and faster) to program scrollable scenes than manually changing the position of [CanvasItem](class_canvasitem.md)-based nodes.

Cameras register themselves in the nearest [Viewport](class_viewport.md) node (when ascending the tree). Only one camera can be active per viewport. If no viewport is available ascending the tree, the camera will register in the global viewport.

This node is intended to be a simple helper to get things going quickly, but more functionality may be desired to change how the camera works. To make your own custom camera node, inherit it from [Node2D](class_node2d.md) and change the transform of the canvas by setting [Viewport.canvas_transform](class_viewport.md) in [Viewport](class_viewport.md) (you can obtain the current [Viewport](class_viewport.md) by using [Node.get_viewport()](class_node.md)).

Note that the **Camera2D** node's [Node2D.global_position](class_node2d.md) doesn't represent the actual position of the screen, which may differ due to applied smoothing or limits. You can use `get_screen_center_position()` to get the real position. Same for the node's [Node2D.global_rotation](class_node2d.md) which may be different due to applied rotation smoothing. You can use `get_screen_rotation()` to get the current rotation of the screen.



## Tutorials


- [2D Platformer Demo](https://godotengine.org/asset-library/asset/2727)

- [2D Isometric Demo](https://godotengine.org/asset-library/asset/2718)



## Properties




```text
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`AnchorMode<enum_Camera2D_AnchorMode>`                           | :ref:`anchor_mode<class_Camera2D_property_anchor_mode>`                               | ``1``             |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`Node<class_Node>`                                               | :ref:`custom_viewport<class_Camera2D_property_custom_viewport>`                       |                   |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`                                             | :ref:`drag_bottom_margin<class_Camera2D_property_drag_bottom_margin>`                 | ``0.2``           |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`                                               | :ref:`drag_horizontal_enabled<class_Camera2D_property_drag_horizontal_enabled>`       | ``false``         |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`                                             | :ref:`drag_horizontal_offset<class_Camera2D_property_drag_horizontal_offset>`         | ``0.0``           |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`                                             | :ref:`drag_left_margin<class_Camera2D_property_drag_left_margin>`                     | ``0.2``           |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`                                             | :ref:`drag_right_margin<class_Camera2D_property_drag_right_margin>`                   | ``0.2``           |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`                                             | :ref:`drag_top_margin<class_Camera2D_property_drag_top_margin>`                       | ``0.2``           |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`                                               | :ref:`drag_vertical_enabled<class_Camera2D_property_drag_vertical_enabled>`           | ``false``         |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`                                             | :ref:`drag_vertical_offset<class_Camera2D_property_drag_vertical_offset>`             | ``0.0``           |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`                                               | :ref:`editor_draw_drag_margin<class_Camera2D_property_editor_draw_drag_margin>`       | ``false``         |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`                                               | :ref:`editor_draw_limits<class_Camera2D_property_editor_draw_limits>`                 | ``false``         |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`                                               | :ref:`editor_draw_screen<class_Camera2D_property_editor_draw_screen>`                 | ``true``          |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`                                               | :ref:`enabled<class_Camera2D_property_enabled>`                                       | ``true``          |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`                                               | :ref:`ignore_rotation<class_Camera2D_property_ignore_rotation>`                       | ``true``          |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`int<class_int>`                                                 | :ref:`limit_bottom<class_Camera2D_property_limit_bottom>`                             | ``10000000``      |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`                                               | :ref:`limit_enabled<class_Camera2D_property_limit_enabled>`                           | ``true``          |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`int<class_int>`                                                 | :ref:`limit_left<class_Camera2D_property_limit_left>`                                 | ``-10000000``     |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`int<class_int>`                                                 | :ref:`limit_right<class_Camera2D_property_limit_right>`                               | ``10000000``      |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`                                               | :ref:`limit_smoothed<class_Camera2D_property_limit_smoothed>`                         | ``false``         |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`int<class_int>`                                                 | :ref:`limit_top<class_Camera2D_property_limit_top>`                                   | ``-10000000``     |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`Vector2<class_Vector2>`                                         | :ref:`offset<class_Camera2D_property_offset>`                                         | ``Vector2(0, 0)`` |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`                                               | :ref:`position_smoothing_enabled<class_Camera2D_property_position_smoothing_enabled>` | ``false``         |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`                                             | :ref:`position_smoothing_speed<class_Camera2D_property_position_smoothing_speed>`     | ``5.0``           |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`Camera2DProcessCallback<enum_Camera2D_Camera2DProcessCallback>` | :ref:`process_callback<class_Camera2D_property_process_callback>`                     | ``1``             |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`                                               | :ref:`rotation_smoothing_enabled<class_Camera2D_property_rotation_smoothing_enabled>` | ``false``         |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`                                             | :ref:`rotation_smoothing_speed<class_Camera2D_property_rotation_smoothing_speed>`     | ``5.0``           |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
| :ref:`Vector2<class_Vector2>`                                         | :ref:`zoom<class_Camera2D_property_zoom>`                                             | ``Vector2(1, 1)`` |
+-----------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------------------+
```




## Methods




```text
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`align<class_Camera2D_method_align>`\ (\ )                                                                                                            |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`force_update_scroll<class_Camera2D_method_force_update_scroll>`\ (\ )                                                                                |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`     | :ref:`get_drag_margin<class_Camera2D_method_get_drag_margin>`\ (\ margin\: :ref:`Side<enum_@GlobalScope_Side>`\ ) |const|                                  |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`         | :ref:`get_limit<class_Camera2D_method_get_limit>`\ (\ margin\: :ref:`Side<enum_@GlobalScope_Side>`\ ) |const|                                              |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`get_screen_center_position<class_Camera2D_method_get_screen_center_position>`\ (\ ) |const|                                                          |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`     | :ref:`get_screen_rotation<class_Camera2D_method_get_screen_rotation>`\ (\ ) |const|                                                                        |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`get_target_position<class_Camera2D_method_get_target_position>`\ (\ ) |const|                                                                        |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`       | :ref:`is_current<class_Camera2D_method_is_current>`\ (\ ) |const|                                                                                          |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`make_current<class_Camera2D_method_make_current>`\ (\ )                                                                                              |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`reset_smoothing<class_Camera2D_method_reset_smoothing>`\ (\ )                                                                                        |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_drag_margin<class_Camera2D_method_set_drag_margin>`\ (\ margin\: :ref:`Side<enum_@GlobalScope_Side>`, drag_margin\: :ref:`float<class_float>`\ ) |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_limit<class_Camera2D_method_set_limit>`\ (\ margin\: :ref:`Side<enum_@GlobalScope_Side>`, limit\: :ref:`int<class_int>`\ )                       |
+-------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **AnchorMode**: `🔗`




The camera's position is fixed so that the top-left corner is always at the origin.




The camera's position takes into account vertical/horizontal offsets and the screen size.


----



enum **Camera2DProcessCallback**: `🔗`




The camera updates during physics frames (see [Node.NOTIFICATION_INTERNAL_PHYSICS_PROCESS](class_node.md)).




The camera updates during process frames (see [Node.NOTIFICATION_INTERNAL_PROCESS](class_node.md)).


----



## Property Descriptions






- |void| **set_anchor_mode**\ (\ value\: `AnchorMode`\ )
- `AnchorMode` **get_anchor_mode**\ (\ )

The Camera2D's anchor point.


----





- |void| **set_custom_viewport**\ (\ value\: [Node](class_node.md)\ )
- [Node](class_node.md) **get_custom_viewport**\ (\ )

The custom [Viewport](class_viewport.md) node attached to the **Camera2D**. If `null` or not a [Viewport](class_viewport.md), uses the default viewport instead.


----





- |void| **set_drag_margin**\ (\ margin\: [Side](class_@globalscope.md), drag_margin\: [float](class_float.md)\ )
- [float](class_float.md) **get_drag_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

Bottom margin needed to drag the camera. A value of `1` makes the camera move only when reaching the bottom edge of the screen.


----





- |void| **set_drag_horizontal_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_drag_horizontal_enabled**\ (\ )

If `true`, the camera only moves when reaching the horizontal (left and right) drag margins. If `false`, the camera moves horizontally regardless of margins.


----





- |void| **set_drag_horizontal_offset**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_drag_horizontal_offset**\ (\ )

The relative horizontal drag offset of the camera between the right (`-1`) and left (`1`) drag margins.

**Note:** Used to set the initial horizontal drag offset; determine the current offset; or force the current offset. It's not automatically updated when `drag_horizontal_enabled` is `true` or the drag margins are changed.


----





- |void| **set_drag_margin**\ (\ margin\: [Side](class_@globalscope.md), drag_margin\: [float](class_float.md)\ )
- [float](class_float.md) **get_drag_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

Left margin needed to drag the camera. A value of `1` makes the camera move only when reaching the left edge of the screen.


----





- |void| **set_drag_margin**\ (\ margin\: [Side](class_@globalscope.md), drag_margin\: [float](class_float.md)\ )
- [float](class_float.md) **get_drag_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

Right margin needed to drag the camera. A value of `1` makes the camera move only when reaching the right edge of the screen.


----





- |void| **set_drag_margin**\ (\ margin\: [Side](class_@globalscope.md), drag_margin\: [float](class_float.md)\ )
- [float](class_float.md) **get_drag_margin**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

Top margin needed to drag the camera. A value of `1` makes the camera move only when reaching the top edge of the screen.


----





- |void| **set_drag_vertical_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_drag_vertical_enabled**\ (\ )

If `true`, the camera only moves when reaching the vertical (top and bottom) drag margins. If `false`, the camera moves vertically regardless of the drag margins.


----





- |void| **set_drag_vertical_offset**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_drag_vertical_offset**\ (\ )

The relative vertical drag offset of the camera between the bottom (`-1`) and top (`1`) drag margins.

**Note:** Used to set the initial vertical drag offset; determine the current offset; or force the current offset. It's not automatically updated when `drag_vertical_enabled` is `true` or the drag margins are changed.


----





- |void| **set_margin_drawing_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_margin_drawing_enabled**\ (\ )

If `true`, draws the camera's drag margin rectangle in the editor.


----





- |void| **set_limit_drawing_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_limit_drawing_enabled**\ (\ )

If `true`, draws the camera's limits rectangle in the editor.


----





- |void| **set_screen_drawing_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_screen_drawing_enabled**\ (\ )

If `true`, draws the camera's screen rectangle in the editor.


----





- |void| **set_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_enabled**\ (\ )

Controls whether the camera can be active or not. If `true`, the **Camera2D** will become the main camera when it enters the scene tree and there is no active camera currently (see [Viewport.get_camera_2d()](class_viewport.md)).

When the camera is currently active and `enabled` is set to `false`, the next enabled **Camera2D** in the scene tree will become active.


----





- |void| **set_ignore_rotation**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_ignoring_rotation**\ (\ )

If `true`, the camera's rendered view is not affected by its [Node2D.rotation](class_node2d.md) and [Node2D.global_rotation](class_node2d.md).


----





- |void| **set_limit**\ (\ margin\: [Side](class_@globalscope.md), limit\: [int](class_int.md)\ )
- [int](class_int.md) **get_limit**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

Bottom scroll limit in pixels. The camera stops moving when reaching this value, but `offset` can push the view past the limit.


----





- |void| **set_limit_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_limit_enabled**\ (\ )

If `true`, the limits will be enabled. Disabling this will allow the camera to focus anywhere, when the four `limit_*` properties will not work.


----





- |void| **set_limit**\ (\ margin\: [Side](class_@globalscope.md), limit\: [int](class_int.md)\ )
- [int](class_int.md) **get_limit**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

Left scroll limit in pixels. The camera stops moving when reaching this value, but `offset` can push the view past the limit.


----





- |void| **set_limit**\ (\ margin\: [Side](class_@globalscope.md), limit\: [int](class_int.md)\ )
- [int](class_int.md) **get_limit**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

Right scroll limit in pixels. The camera stops moving when reaching this value, but `offset` can push the view past the limit.


----





- |void| **set_limit_smoothing_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_limit_smoothing_enabled**\ (\ )

If `true`, the camera smoothly stops when reaches its limits.

This property has no effect if `position_smoothing_enabled` is `false`.

**Note:** To immediately update the camera's position to be within limits without smoothing, even with this setting enabled, invoke `reset_smoothing()`.


----





- |void| **set_limit**\ (\ margin\: [Side](class_@globalscope.md), limit\: [int](class_int.md)\ )
- [int](class_int.md) **get_limit**\ (\ margin\: [Side](class_@globalscope.md)\ ) |const|

Top scroll limit in pixels. The camera stops moving when reaching this value, but `offset` can push the view past the limit.


----





- |void| **set_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_offset**\ (\ )

The camera's relative offset. Useful for looking around or camera shake animations. The offsetted camera can go past the limits defined in `limit_top`, `limit_bottom`, `limit_left` and `limit_right`.


----





- |void| **set_position_smoothing_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_position_smoothing_enabled**\ (\ )

If `true`, the camera's view smoothly moves towards its target position at `position_smoothing_speed`.


----





- |void| **set_position_smoothing_speed**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_position_smoothing_speed**\ (\ )

Speed in pixels per second of the camera's smoothing effect when `position_smoothing_enabled` is `true`.


----





- |void| **set_process_callback**\ (\ value\: `Camera2DProcessCallback`\ )
- `Camera2DProcessCallback` **get_process_callback**\ (\ )

The camera's process callback.


----





- |void| **set_rotation_smoothing_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_rotation_smoothing_enabled**\ (\ )

If `true`, the camera's view smoothly rotates, via asymptotic smoothing, to align with its target rotation at `rotation_smoothing_speed`.

**Note:** This property has no effect if `ignore_rotation` is `true`.


----





- |void| **set_rotation_smoothing_speed**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_rotation_smoothing_speed**\ (\ )

The angular, asymptotic speed of the camera's rotation smoothing effect when `rotation_smoothing_enabled` is `true`.


----





- |void| **set_zoom**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_zoom**\ (\ )

The camera's zoom. Higher values are more zoomed in. For example, a zoom of `Vector2(2.0, 2.0)` will be twice as zoomed in on each axis (the view covers an area four times smaller). In contrast, a zoom of `Vector2(0.5, 0.5)` will be twice as zoomed out on each axis (the view covers an area four times larger). The X and Y components should generally always be set to the same value, unless you wish to stretch the camera view.

**Note:** [FontFile.oversampling](class_fontfile.md) does *not* take **Camera2D** zoom into account. This means that zooming in/out will cause bitmap fonts and rasterized (non-MSDF) dynamic fonts to appear blurry or pixelated unless the font is part of a [CanvasLayer](class_canvaslayer.md) that makes it ignore camera zoom. To ensure text remains crisp regardless of zoom, you can enable MSDF font rendering by enabling [ProjectSettings.gui/theme/default_font_multichannel_signed_distance_field](class_projectsettings.md) (applies to the default project font only), or enabling **Multichannel Signed Distance Field** in the import options of a DynamicFont for custom fonts. On system fonts, [SystemFont.multichannel_signed_distance_field](class_systemfont.md) can be enabled in the inspector.


----



## Method Descriptions




|void| **align**\ (\ ) `🔗`

Aligns the camera to the tracked node.

**Note:** Calling `force_update_scroll()` after this method is not required.


----



|void| **force_update_scroll**\ (\ ) `🔗`

Forces the camera to update scroll immediately.


----




Returns the specified [Side](class_@globalscope.md)'s margin. See also `drag_bottom_margin`, `drag_top_margin`, `drag_left_margin`, and `drag_right_margin`.


----




Returns the camera limit for the specified [Side](class_@globalscope.md). See also `limit_bottom`, `limit_top`, `limit_left`, and `limit_right`.


----




Returns the center of the screen from this camera's point of view, in global coordinates.

**Note:** The exact targeted position of the camera may be different. See `get_target_position()`.


----




Returns the current screen rotation from this camera's point of view.

**Note:** The screen rotation can be different from [Node2D.global_rotation](class_node2d.md) if the camera is rotating smoothly due to `rotation_smoothing_enabled`.


----




Returns this camera's target position, in global coordinates.

**Note:** The returned value is not the same as [Node2D.global_position](class_node2d.md), as it is affected by the drag properties. It is also not the same as the current position if `position_smoothing_enabled` is `true` (see `get_screen_center_position()`).


----




Returns `true` if this **Camera2D** is the active camera (see [Viewport.get_camera_2d()](class_viewport.md)).


----



|void| **make_current**\ (\ ) `🔗`

Forces this **Camera2D** to become the current active one. `enabled` must be `true`.


----



|void| **reset_smoothing**\ (\ ) `🔗`

Sets the camera's position immediately to its current smoothing destination.

This method has no effect if `position_smoothing_enabled` is `false`.


----



|void| **set_drag_margin**\ (\ margin\: [Side](class_@globalscope.md), drag_margin\: [float](class_float.md)\ ) `🔗`

Sets the specified [Side](class_@globalscope.md)'s margin. See also `drag_bottom_margin`, `drag_top_margin`, `drag_left_margin`, and `drag_right_margin`.


----



|void| **set_limit**\ (\ margin\: [Side](class_@globalscope.md), limit\: [int](class_int.md)\ ) `🔗`

Sets the camera limit for the specified [Side](class_@globalscope.md). See also `limit_bottom`, `limit_top`, `limit_left`, and `limit_right`.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [Viewport](class_viewport.md) · [float](class_float.md) · [bool](class_bool.md) · [int](class_int.md) · [Vector2](class_vector2.md) · [@GlobalScope](class_@globalscope.md) · [FontFile](class_fontfile.md) · [CanvasLayer](class_canvaslayer.md) · [ProjectSettings](class_projectsettings.md) · [SystemFont](class_systemfont.md)
