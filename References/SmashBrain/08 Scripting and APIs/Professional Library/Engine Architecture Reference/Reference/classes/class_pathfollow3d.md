---
title: "Godot 4.7 - PathFollow3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_pathfollow3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_pathfollow3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_pathfollow3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# PathFollow3D


**Inherits:** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Point sampler for a [Path3D](https://docs.godotengine.org/en/4.7/classes/class_path3d.html).



## Description


This node takes its parent [Path3D](https://docs.godotengine.org/en/4.7/classes/class_path3d.html), and returns the coordinates of a point within it, given a distance from the first vertex.

It is useful for making other nodes follow a path, without coding the movement pattern. For that, the nodes must be children of this node. The descendant nodes will then move accordingly when setting the `progress` in this node.



## Properties




```text
+-----------------------------------------------------+---------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                             | :ref:`cubic_interp<class_PathFollow3D_property_cubic_interp>`       | ``true``  |
+-----------------------------------------------------+---------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                           | :ref:`h_offset<class_PathFollow3D_property_h_offset>`               | ``0.0``   |
+-----------------------------------------------------+---------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                             | :ref:`loop<class_PathFollow3D_property_loop>`                       | ``true``  |
+-----------------------------------------------------+---------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                           | :ref:`progress<class_PathFollow3D_property_progress>`               | ``0.0``   |
+-----------------------------------------------------+---------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                           | :ref:`progress_ratio<class_PathFollow3D_property_progress_ratio>`   | ``0.0``   |
+-----------------------------------------------------+---------------------------------------------------------------------+-----------+
| :ref:`RotationMode<enum_PathFollow3D_RotationMode>` | :ref:`rotation_mode<class_PathFollow3D_property_rotation_mode>`     | ``3``     |
+-----------------------------------------------------+---------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                             | :ref:`tilt_enabled<class_PathFollow3D_property_tilt_enabled>`       | ``true``  |
+-----------------------------------------------------+---------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                             | :ref:`use_model_front<class_PathFollow3D_property_use_model_front>` | ``false`` |
+-----------------------------------------------------+---------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                           | :ref:`v_offset<class_PathFollow3D_property_v_offset>`               | ``0.0``   |
+-----------------------------------------------------+---------------------------------------------------------------------+-----------+
```




## Methods




```text
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`correct_posture<class_PathFollow3D_method_correct_posture>`\ (\ transform\: :ref:`Transform3D<class_Transform3D>`, rotation_mode\: :ref:`RotationMode<enum_PathFollow3D_RotationMode>`\ ) |static| |
+---------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **RotationMode**: `🔗`




Forbids the PathFollow3D to rotate.




Allows the PathFollow3D to rotate in the Y axis only.




Allows the PathFollow3D to rotate in both the X, and Y axes.




Allows the PathFollow3D to rotate in any axis.




Uses the up vector information in a [Curve3D](class_curve3d.md) to enforce orientation. This rotation mode requires the [Path3D](https://docs.godotengine.org/en/4.7/classes/class_path3d.html)'s [Curve3D.up_vector_enabled](class_curve3d.md) property to be set to `true`.


----



## Property Descriptions






- |void| **set_cubic_interpolation**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_cubic_interpolation**\ (\ )

If `true`, the position between two cached points is interpolated cubically, and linearly otherwise.

The points along the [Curve3D](class_curve3d.md) of the [Path3D](https://docs.godotengine.org/en/4.7/classes/class_path3d.html) are precomputed before use, for faster calculations. The point at the requested offset is then calculated interpolating between two adjacent cached points. This may present a problem if the curve makes sharp turns, as the cached points may not follow the curve closely enough.

There are two answers to this problem: either increase the number of cached points and increase memory consumption, or make a cubic interpolation between two points at the cost of (slightly) slower calculations.


----





- |void| **set_h_offset**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_h_offset**\ (\ )

The node's offset along the curve.


----





- |void| **set_loop**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **has_loop**\ (\ )

If `true`, any offset outside the path's length will wrap around, instead of stopping at the ends. Use it for cyclic paths.


----





- |void| **set_progress**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_progress**\ (\ )

The distance from the first vertex, measured in 3D units along the path. Changing this value sets this node's position to a point within the path.


----





- |void| **set_progress_ratio**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_progress_ratio**\ (\ )

The distance from the first vertex, considering 0.0 as the first vertex and 1.0 as the last. This is just another way of expressing the progress within the path, as the progress supplied is multiplied internally by the path's length.

It can be set or get only if the **PathFollow3D** is the child of a [Path3D](https://docs.godotengine.org/en/4.7/classes/class_path3d.html) which is part of the scene tree, and that this [Path3D](https://docs.godotengine.org/en/4.7/classes/class_path3d.html) has a [Curve3D](class_curve3d.md) with a non-zero length. Otherwise, trying to set this field will print an error, and getting this field will return `0.0`.


----





- |void| **set_rotation_mode**\ (\ value\: `RotationMode`\ )
- `RotationMode` **get_rotation_mode**\ (\ )

Allows or forbids rotation on one or more axes, depending on the `RotationMode` constants being used.


----





- |void| **set_tilt_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_tilt_enabled**\ (\ )

If `true`, the tilt property of [Curve3D](class_curve3d.md) takes effect.


----





- |void| **set_use_model_front**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_using_model_front**\ (\ )

If `true`, the node moves on the travel path with orienting the +Z axis as forward. See also [Vector3.FORWARD](class_vector3.md) and [Vector3.MODEL_FRONT](class_vector3.md).


----





- |void| **set_v_offset**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_v_offset**\ (\ )

The node's offset perpendicular to the curve.


----



## Method Descriptions





Correct the `transform`. `rotation_mode` implicitly specifies how posture (forward, up and sideway direction) is calculated.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [bool](class_bool.md) · [float](class_float.md) · [Transform3D](class_transform3d.md) · [Curve3D](class_curve3d.md) · [Vector3](class_vector3.md)
