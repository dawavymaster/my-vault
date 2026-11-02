---
title: "Godot 4.7 - AnimationNodeBlendSpace2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_animationnodeblendspace2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_animationnodeblendspace2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_animationnodeblendspace2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# AnimationNodeBlendSpace2D


**Inherits:** [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html) **<** [AnimationNode](class_animationnode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A set of [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html)\ s placed on 2D coordinates, crossfading between the three adjacent ones. Used by [AnimationTree](class_animationtree.md).



## Description


A resource used by [AnimationNodeBlendTree](class_animationnodeblendtree.md).

**AnimationNodeBlendSpace2D** represents a virtual 2D space on which [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html)\ s are placed. Outputs the linear blend of the three adjacent animations using a [Vector2](class_vector2.md) weight. Adjacent in this context means the three [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html)\ s making up the triangle that contains the current value.

You can add vertices to the blend space with `add_blend_point()` and automatically triangulate it by setting `auto_triangles` to `true`. Otherwise, use `add_triangle()` and `remove_triangle()` to triangulate the blend space by hand.



## Tutorials


- [Using AnimationTree](../tutorials/animation/animation_tree.md)

- [Third Person Shooter (TPS) Demo](https://godotengine.org/asset-library/asset/2710)



## Properties




```text
+------------------------------------------------------------+--------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                    | :ref:`auto_triangles<class_AnimationNodeBlendSpace2D_property_auto_triangles>` | ``true``              |
+------------------------------------------------------------+--------------------------------------------------------------------------------+-----------------------+
| :ref:`BlendMode<enum_AnimationNodeBlendSpace2D_BlendMode>` | :ref:`blend_mode<class_AnimationNodeBlendSpace2D_property_blend_mode>`         | ``0``                 |
+------------------------------------------------------------+--------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                  | :ref:`cyclic_length<class_AnimationNodeBlendSpace2D_property_cyclic_length>`   | ``0.0``               |
+------------------------------------------------------------+--------------------------------------------------------------------------------+-----------------------+
| :ref:`Vector2<class_Vector2>`                              | :ref:`max_space<class_AnimationNodeBlendSpace2D_property_max_space>`           | ``Vector2(1, 1)``     |
+------------------------------------------------------------+--------------------------------------------------------------------------------+-----------------------+
| :ref:`Vector2<class_Vector2>`                              | :ref:`min_space<class_AnimationNodeBlendSpace2D_property_min_space>`           | ``Vector2(-1, -1)``   |
+------------------------------------------------------------+--------------------------------------------------------------------------------+-----------------------+
| :ref:`Vector2<class_Vector2>`                              | :ref:`snap<class_AnimationNodeBlendSpace2D_property_snap>`                     | ``Vector2(0.1, 0.1)`` |
+------------------------------------------------------------+--------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                    | :ref:`sync<class_AnimationNodeBlendSpace2D_property_sync>`                     |                       |
+------------------------------------------------------------+--------------------------------------------------------------------------------+-----------------------+
| :ref:`SyncMode<enum_AnimationNodeBlendSpace2D_SyncMode>`   | :ref:`sync_mode<class_AnimationNodeBlendSpace2D_property_sync_mode>`           | ``0``                 |
+------------------------------------------------------------+--------------------------------------------------------------------------------+-----------------------+
| :ref:`String<class_String>`                                | :ref:`x_label<class_AnimationNodeBlendSpace2D_property_x_label>`               | ``"x"``               |
+------------------------------------------------------------+--------------------------------------------------------------------------------+-----------------------+
| :ref:`String<class_String>`                                | :ref:`y_label<class_AnimationNodeBlendSpace2D_property_y_label>`               | ``"y"``               |
+------------------------------------------------------------+--------------------------------------------------------------------------------+-----------------------+
```




## Methods




```text
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`add_blend_point<class_AnimationNodeBlendSpace2D_method_add_blend_point>`\ (\ node\: :ref:`AnimationRootNode<class_AnimationRootNode>`, pos\: :ref:`Vector2<class_Vector2>`, at_index\: :ref:`int<class_int>` = -1, name\: :ref:`StringName<class_StringName>` = &""\ ) |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`add_triangle<class_AnimationNodeBlendSpace2D_method_add_triangle>`\ (\ x\: :ref:`int<class_int>`, y\: :ref:`int<class_int>`, z\: :ref:`int<class_int>`, at_index\: :ref:`int<class_int>` = -1\ )                                                                       |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                             | :ref:`find_blend_point_by_name<class_AnimationNodeBlendSpace2D_method_find_blend_point_by_name>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                                                                                                                   |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                             | :ref:`get_blend_point_count<class_AnimationNodeBlendSpace2D_method_get_blend_point_count>`\ (\ ) |const|                                                                                                                                                                     |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`StringName<class_StringName>`               | :ref:`get_blend_point_name<class_AnimationNodeBlendSpace2D_method_get_blend_point_name>`\ (\ point\: :ref:`int<class_int>`\ ) |const|                                                                                                                                        |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AnimationRootNode<class_AnimationRootNode>` | :ref:`get_blend_point_node<class_AnimationNodeBlendSpace2D_method_get_blend_point_node>`\ (\ point\: :ref:`int<class_int>`\ ) |const|                                                                                                                                        |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                     | :ref:`get_blend_point_position<class_AnimationNodeBlendSpace2D_method_get_blend_point_position>`\ (\ point\: :ref:`int<class_int>`\ ) |const|                                                                                                                                |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                             | :ref:`get_triangle_count<class_AnimationNodeBlendSpace2D_method_get_triangle_count>`\ (\ ) |const|                                                                                                                                                                           |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                             | :ref:`get_triangle_point<class_AnimationNodeBlendSpace2D_method_get_triangle_point>`\ (\ triangle\: :ref:`int<class_int>`, point\: :ref:`int<class_int>`\ )                                                                                                                  |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`remove_blend_point<class_AnimationNodeBlendSpace2D_method_remove_blend_point>`\ (\ point\: :ref:`int<class_int>`\ )                                                                                                                                                    |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`remove_triangle<class_AnimationNodeBlendSpace2D_method_remove_triangle>`\ (\ triangle\: :ref:`int<class_int>`\ )                                                                                                                                                       |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`reorder_blend_point<class_AnimationNodeBlendSpace2D_method_reorder_blend_point>`\ (\ from_index\: :ref:`int<class_int>`, to_index\: :ref:`int<class_int>`\ )                                                                                                           |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_blend_point_name<class_AnimationNodeBlendSpace2D_method_set_blend_point_name>`\ (\ point\: :ref:`int<class_int>`, name\: :ref:`StringName<class_StringName>`\ )                                                                                                    |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_blend_point_node<class_AnimationNodeBlendSpace2D_method_set_blend_point_node>`\ (\ point\: :ref:`int<class_int>`, node\: :ref:`AnimationRootNode<class_AnimationRootNode>`\ )                                                                                      |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`set_blend_point_position<class_AnimationNodeBlendSpace2D_method_set_blend_point_position>`\ (\ point\: :ref:`int<class_int>`, pos\: :ref:`Vector2<class_Vector2>`\ )                                                                                                   |
+---------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**triangles_updated**\ (\ ) `🔗`

Emitted every time the blend space's triangles are created, removed, or when one of their vertices changes position.


----



## Enumerations




enum **BlendMode**: `🔗`




The interpolation between animations is linear.




The blend space plays the animation of the animation node which blending position is closest to. Useful for frame-by-frame 2D animations.




Similar to `BLEND_MODE_DISCRETE`, but starts the new animation at the last animation's playback position.


----



enum **SyncMode**: `🔗`




Inactive animations are frozen and do not advance.




Inactive animations advance with a weight of `0`. This is equivalent to the previous `sync = true` behavior.




All animations are time-scaled so they stay in sync, with the cycle length dynamically computed from active blend weights. This is self-normalizing: a solo animation plays at normal speed.

**Note:** If you apply [AnimationNodeTimeSeek](class_animationnodetimeseek.md) to the result when handling animations of different lengths, synchronization will be broken. In such cases, it is recommended to use [AnimationNodeAnimation.use_custom_timeline](class_animationnodeanimation.md) to align the animation lengths.




All animations are time-scaled so they complete one cycle in `cyclic_length` seconds, keeping them in sync regardless of their individual lengths.

**Note:** If you apply [AnimationNodeTimeSeek](class_animationnodetimeseek.md) to the result when handling animations of different lengths, synchronization will be broken. In such cases, it is recommended to use [AnimationNodeAnimation.use_custom_timeline](class_animationnodeanimation.md) to align the animation lengths.


----



## Property Descriptions






- |void| **set_auto_triangles**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_auto_triangles**\ (\ )

If `true`, the blend space is triangulated automatically. The mesh updates every time you add or remove points with `add_blend_point()` and `remove_blend_point()`.


----





- |void| **set_blend_mode**\ (\ value\: `BlendMode`\ )
- `BlendMode` **get_blend_mode**\ (\ )

Controls the interpolation between animations.


----





- |void| **set_cyclic_length**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_cyclic_length**\ (\ )

The cycle length in seconds used by `SYNC_MODE_CYCLIC_CONSTANT`. All animations are time-scaled so they complete one full cycle in this duration. Must be greater than `0` for cyclic sync to take effect.


----





- |void| **set_max_space**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_max_space**\ (\ )

The blend space's X and Y axes' upper limit for the points' position. See `add_blend_point()`.


----





- |void| **set_min_space**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_min_space**\ (\ )

The blend space's X and Y axes' lower limit for the points' position. See `add_blend_point()`.


----





- |void| **set_snap**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_snap**\ (\ )

Position increment to snap to when moving a point.


----





- |void| **set_use_sync**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_using_sync**\ (\ )

**Deprecated:** Use `sync_mode` instead.

If `true`, sync mode is enabled (equivalent to `SYNC_MODE_INDEPENDENT`). This property is kept for backward compatibility.


----





- |void| **set_sync_mode**\ (\ value\: `SyncMode`\ )
- `SyncMode` **get_sync_mode**\ (\ )

Controls how animations are synced when blended. See `SyncMode` for available options.


----





- |void| **set_x_label**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_x_label**\ (\ )

Name of the blend space's X axis.


----





- |void| **set_y_label**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_y_label**\ (\ )

Name of the blend space's Y axis.


----



## Method Descriptions




|void| **add_blend_point**\ (\ node\: [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html), pos\: [Vector2](class_vector2.md), at_index\: [int](class_int.md) = -1, name\: [StringName](class_stringname.md) = &""\ ) `🔗`

Adds a new point with `name` that represents a `node` at the position set by `pos`. You can insert it at a specific index using the `at_index` argument. If you use the default value for `at_index`, the point is inserted at the end of the blend points array.

**Note:** If no name is provided, safe index is used as reference. In the future, empty names will be deprecated, so explicitly passing a name is recommended.


----



|void| **add_triangle**\ (\ x\: [int](class_int.md), y\: [int](class_int.md), z\: [int](class_int.md), at_index\: [int](class_int.md) = -1\ ) `🔗`

Creates a new triangle using three points `x`, `y`, and `z`. Triangles can overlap. You can insert the triangle at a specific index using the `at_index` argument. If you use the default value for `at_index`, the point is inserted at the end of the blend points array.


----




Returns the index of the blend point with the given `name`. Returns `-1` if no blend point with that name is found.


----




Returns the number of points in the blend space.


----




Returns the name of the blend point at index `point`.


----




Returns the [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html) referenced by the point at index `point`.


----




Returns the position of the point at index `point`.


----




Returns the number of triangles in the blend space.


----




Returns the position of the point at index `point` in the triangle of index `triangle`.


----



|void| **remove_blend_point**\ (\ point\: [int](class_int.md)\ ) `🔗`

Removes the point at index `point` from the blend space.


----



|void| **remove_triangle**\ (\ triangle\: [int](class_int.md)\ ) `🔗`

Removes the triangle at index `triangle` from the blend space.


----



|void| **reorder_blend_point**\ (\ from_index\: [int](class_int.md), to_index\: [int](class_int.md)\ ) `🔗`

Swaps the blend points at indices `from_index` and `to_index`, exchanging their positions and properties.


----



|void| **set_blend_point_name**\ (\ point\: [int](class_int.md), name\: [StringName](class_stringname.md)\ ) `🔗`

Sets the name of the blend point at index `point`. If the name conflicts with an existing point, a unique name will be generated automatically.


----



|void| **set_blend_point_node**\ (\ point\: [int](class_int.md), node\: [AnimationRootNode](https://docs.godotengine.org/en/4.7/classes/class_animationrootnode.html)\ ) `🔗`

Changes the [AnimationNode](class_animationnode.md) referenced by the point at index `point`.


----



|void| **set_blend_point_position**\ (\ point\: [int](class_int.md), pos\: [Vector2](class_vector2.md)\ ) `🔗`

Updates the position of the point at index `point` in the blend space.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [AnimationNode](class_animationnode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [AnimationTree](class_animationtree.md) · [AnimationNodeBlendTree](class_animationnodeblendtree.md) · [Vector2](class_vector2.md) · [bool](class_bool.md) · [float](class_float.md) · [String](class_string.md) · [int](class_int.md) · [StringName](class_stringname.md) · [AnimationNodeTimeSeek](class_animationnodetimeseek.md) · [AnimationNodeAnimation](class_animationnodeanimation.md) · [Using AnimationTree](../tutorials/animation/animation_tree.md)
