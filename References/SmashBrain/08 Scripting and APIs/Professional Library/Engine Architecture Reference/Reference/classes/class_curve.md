---
title: "Godot 4.7 - Curve"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "mathematics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_curve.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_curve.rst) · [Unmodified local source](../../Source%20Files/classes/class_curve.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Curve


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A mathematical curve.



## Description


This resource describes a mathematical curve by defining a set of points and tangents at each point. By default, it ranges between `0` and `1` on the X and Y axes, but these ranges can be changed.

Please note that many resources and nodes assume they are given *unit curves*. A unit curve is a curve whose domain (the X axis) is between `0` and `1`. Some examples of unit curve usage are [CPUParticles2D.angle_curve](class_cpuparticles2d.md) and [Line2D.width_curve](class_line2d.md).



## Properties




```text
+-------------------------------+--------------------------------------------------------------------------------------+-------------------+
| :ref:`int<class_int>`         | :ref:`bake_resolution<class_Curve_property_bake_resolution>`                         | ``100``           |
+-------------------------------+--------------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`     | :ref:`max_domain<class_Curve_property_max_domain>`                                   | ``1.0``           |
+-------------------------------+--------------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`     | :ref:`max_value<class_Curve_property_max_value>`                                     | ``1.0``           |
+-------------------------------+--------------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`     | :ref:`min_domain<class_Curve_property_min_domain>`                                   | ``0.0``           |
+-------------------------------+--------------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`     | :ref:`min_value<class_Curve_property_min_value>`                                     | ``0.0``           |
+-------------------------------+--------------------------------------------------------------------------------------+-------------------+
| :ref:`int<class_int>`         | :ref:`point_count<class_Curve_property_point_count>`                                 | ``0``             |
+-------------------------------+--------------------------------------------------------------------------------------+-------------------+
| :ref:`int<class_int>`         | :ref:`point_{index}/left_mode<class_Curve_property_point_{index}/left_mode>`         | ``0``             |
+-------------------------------+--------------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`     | :ref:`point_{index}/left_tangent<class_Curve_property_point_{index}/left_tangent>`   | ``0.0``           |
+-------------------------------+--------------------------------------------------------------------------------------+-------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`point_{index}/position<class_Curve_property_point_{index}/position>`           | ``Vector2(0, 0)`` |
+-------------------------------+--------------------------------------------------------------------------------------+-------------------+
| :ref:`int<class_int>`         | :ref:`point_{index}/right_mode<class_Curve_property_point_{index}/right_mode>`       | ``0``             |
+-------------------------------+--------------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`     | :ref:`point_{index}/right_tangent<class_Curve_property_point_{index}/right_tangent>` | ``0.0``           |
+-------------------------------+--------------------------------------------------------------------------------------+-------------------+
```




## Methods




```text
+--------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                      | :ref:`add_point<class_Curve_method_add_point>`\ (\ position\: :ref:`Vector2<class_Vector2>`, left_tangent\: :ref:`float<class_float>` = 0, right_tangent\: :ref:`float<class_float>` = 0, left_mode\: :ref:`TangentMode<enum_Curve_TangentMode>` = 0, right_mode\: :ref:`TangentMode<enum_Curve_TangentMode>` = 0\ ) |
+--------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                     | :ref:`bake<class_Curve_method_bake>`\ (\ )                                                                                                                                                                                                                                                                           |
+--------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                     | :ref:`clean_dupes<class_Curve_method_clean_dupes>`\ (\ )                                                                                                                                                                                                                                                             |
+--------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                     | :ref:`clear_points<class_Curve_method_clear_points>`\ (\ )                                                                                                                                                                                                                                                           |
+--------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                  | :ref:`get_domain_range<class_Curve_method_get_domain_range>`\ (\ ) |const|                                                                                                                                                                                                                                           |
+--------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TangentMode<enum_Curve_TangentMode>` | :ref:`get_point_left_mode<class_Curve_method_get_point_left_mode>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                                                                      |
+--------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                  | :ref:`get_point_left_tangent<class_Curve_method_get_point_left_tangent>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                                                                |
+--------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`              | :ref:`get_point_position<class_Curve_method_get_point_position>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                                                                        |
+--------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`TangentMode<enum_Curve_TangentMode>` | :ref:`get_point_right_mode<class_Curve_method_get_point_right_mode>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                                                                    |
+--------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                  | :ref:`get_point_right_tangent<class_Curve_method_get_point_right_tangent>`\ (\ index\: :ref:`int<class_int>`\ ) |const|                                                                                                                                                                                              |
+--------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                  | :ref:`get_value_range<class_Curve_method_get_value_range>`\ (\ ) |const|                                                                                                                                                                                                                                             |
+--------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                     | :ref:`remove_point<class_Curve_method_remove_point>`\ (\ index\: :ref:`int<class_int>`\ )                                                                                                                                                                                                                            |
+--------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                  | :ref:`sample<class_Curve_method_sample>`\ (\ offset\: :ref:`float<class_float>`\ ) |const|                                                                                                                                                                                                                           |
+--------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                  | :ref:`sample_baked<class_Curve_method_sample_baked>`\ (\ offset\: :ref:`float<class_float>`\ ) |const|                                                                                                                                                                                                               |
+--------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                     | :ref:`set_point_left_mode<class_Curve_method_set_point_left_mode>`\ (\ index\: :ref:`int<class_int>`, mode\: :ref:`TangentMode<enum_Curve_TangentMode>`\ )                                                                                                                                                           |
+--------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                     | :ref:`set_point_left_tangent<class_Curve_method_set_point_left_tangent>`\ (\ index\: :ref:`int<class_int>`, tangent\: :ref:`float<class_float>`\ )                                                                                                                                                                   |
+--------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                      | :ref:`set_point_offset<class_Curve_method_set_point_offset>`\ (\ index\: :ref:`int<class_int>`, offset\: :ref:`float<class_float>`\ )                                                                                                                                                                                |
+--------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                     | :ref:`set_point_right_mode<class_Curve_method_set_point_right_mode>`\ (\ index\: :ref:`int<class_int>`, mode\: :ref:`TangentMode<enum_Curve_TangentMode>`\ )                                                                                                                                                         |
+--------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                     | :ref:`set_point_right_tangent<class_Curve_method_set_point_right_tangent>`\ (\ index\: :ref:`int<class_int>`, tangent\: :ref:`float<class_float>`\ )                                                                                                                                                                 |
+--------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                     | :ref:`set_point_value<class_Curve_method_set_point_value>`\ (\ index\: :ref:`int<class_int>`, y\: :ref:`float<class_float>`\ )                                                                                                                                                                                       |
+--------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**domain_changed**\ (\ ) `🔗`

Emitted when `max_domain` or `min_domain` is changed.


----



**range_changed**\ (\ ) `🔗`

Emitted when `max_value` or `min_value` is changed.


----



## Enumerations




enum **TangentMode**: `🔗`




The tangent on this side of the point is user-defined.




The curve calculates the tangent on this side of the point as the slope halfway towards the adjacent point.




The total number of available tangent modes.


----



## Property Descriptions






- |void| **set_bake_resolution**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_bake_resolution**\ (\ )

The number of points to include in the baked (i.e. cached) curve data.


----





- |void| **set_max_domain**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_max_domain**\ (\ )

The maximum domain (x-coordinate) that points can have.


----





- |void| **set_max_value**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_max_value**\ (\ )

The maximum value (y-coordinate) that points can have. Tangents can cause higher values between points.


----





- |void| **set_min_domain**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_min_domain**\ (\ )

The minimum domain (x-coordinate) that points can have.


----





- |void| **set_min_value**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_min_value**\ (\ )

The minimum value (y-coordinate) that points can have. Tangents can cause lower values between points.


----





- |void| **set_point_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_point_count**\ (\ )

The number of points describing the curve.


----




The left `TangentMode` for the point at `index`.

**Note:** `index` is a value in the `0 .. point_count - 1` range.


----




The left tangent angle (in degrees) for the point at `index`.

**Note:** `index` is a value in the `0 .. point_count - 1` range.


----




The position of the point at `index`.

**Note:** `index` is a value in the `0 .. point_count - 1` range.


----




The right `TangentMode` for the point at `index`.

**Note:** `index` is a value in the `0 .. point_count - 1` range.


----




The right tangent angle (in degrees) for the point at `index`.

**Note:** `index` is a value in the `0 .. point_count - 1` range.


----



## Method Descriptions





Adds a point to the curve. For each side, if the `*_mode` is `TANGENT_LINEAR`, the `*_tangent` angle (in degrees) uses the slope of the curve halfway to the adjacent point. Allows custom assignments to the `*_tangent` angle if `*_mode` is set to `TANGENT_FREE`.


----



|void| **bake**\ (\ ) `🔗`

Recomputes the baked cache of points for the curve.


----



|void| **clean_dupes**\ (\ ) `🔗`

Removes duplicate points, i.e. points that are less than 0.00001 units (engine epsilon value) away from their neighbor on the curve.


----



|void| **clear_points**\ (\ ) `🔗`

Removes all points from the curve.


----




Returns the difference between `min_domain` and `max_domain`.


----




Returns the left `TangentMode` for the point at `index`.


----




Returns the left tangent angle (in degrees) for the point at `index`.


----




Returns the curve coordinates for the point at `index`.


----




Returns the right `TangentMode` for the point at `index`.


----




Returns the right tangent angle (in degrees) for the point at `index`.


----




Returns the difference between `min_value` and `max_value`.


----



|void| **remove_point**\ (\ index\: [int](class_int.md)\ ) `🔗`

Removes the point at `index` from the curve.


----




Returns the Y value for the point that would exist at the X position `offset` along the curve.


----




Returns the Y value for the point that would exist at the X position `offset` along the curve using the baked cache. Bakes the curve's points if not already baked.


----



|void| **set_point_left_mode**\ (\ index\: [int](class_int.md), mode\: `TangentMode`\ ) `🔗`

Sets the left `TangentMode` for the point at `index` to `mode`.


----



|void| **set_point_left_tangent**\ (\ index\: [int](class_int.md), tangent\: [float](class_float.md)\ ) `🔗`

Sets the left tangent angle for the point at `index` to `tangent`.


----




Assigns the horizontal position `offset` to the point at `index`.


----



|void| **set_point_right_mode**\ (\ index\: [int](class_int.md), mode\: `TangentMode`\ ) `🔗`

Sets the right `TangentMode` for the point at `index` to `mode`.


----



|void| **set_point_right_tangent**\ (\ index\: [int](class_int.md), tangent\: [float](class_float.md)\ ) `🔗`

Sets the right tangent angle for the point at `index` to `tangent`.


----



|void| **set_point_value**\ (\ index\: [int](class_int.md), y\: [float](class_float.md)\ ) `🔗`

Assigns the vertical position `y` to the point at `index`.

Related: [Mathematics hub](../../Topic%20Hubs/Mathematics.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [CPUParticles2D](class_cpuparticles2d.md) · [Line2D](class_line2d.md) · [int](class_int.md) · [float](class_float.md) · [Vector2](class_vector2.md)
