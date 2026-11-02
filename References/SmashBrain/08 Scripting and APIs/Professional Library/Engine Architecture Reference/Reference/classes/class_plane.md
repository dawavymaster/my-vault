---
title: "Godot 4.7 - Plane"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "mathematics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_plane.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_plane.rst) · [Unmodified local source](../../Source%20Files/classes/class_plane.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Plane


A plane in Hessian normal form.



## Description


Represents a normalized plane equation. `normal` is the normal of the plane (a, b, c normalized), and `d` is the distance from the origin to the plane (in the direction of "normal"). "Over" or "Above" the plane is considered the side of the plane towards where the normal is pointing.

**Note:** In a boolean context, a plane will evaluate to `false` if all its components equal `0`. Otherwise, a plane will always evaluate to `true`.



## Tutorials


- [Math documentation index](https://docs.godotengine.org/en/4.7/tutorials/math/index.html)



## Properties




```text
+-------------------------------+--------------------------------------------+----------------------+
| :ref:`float<class_float>`     | :ref:`d<class_Plane_property_d>`           | ``0.0``              |
+-------------------------------+--------------------------------------------+----------------------+
| :ref:`Vector3<class_Vector3>` | :ref:`normal<class_Plane_property_normal>` | ``Vector3(0, 0, 0)`` |
+-------------------------------+--------------------------------------------+----------------------+
| :ref:`float<class_float>`     | :ref:`x<class_Plane_property_x>`           | ``0.0``              |
+-------------------------------+--------------------------------------------+----------------------+
| :ref:`float<class_float>`     | :ref:`y<class_Plane_property_y>`           | ``0.0``              |
+-------------------------------+--------------------------------------------+----------------------+
| :ref:`float<class_float>`     | :ref:`z<class_Plane_property_z>`           | ``0.0``              |
+-------------------------------+--------------------------------------------+----------------------+
```




## Constructors




```text
+---------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Plane<class_Plane>` | :ref:`Plane<class_Plane_constructor_Plane>`\ (\ )                                                                                                                             |
+---------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Plane<class_Plane>` | :ref:`Plane<class_Plane_constructor_Plane>`\ (\ from\: :ref:`Plane<class_Plane>`\ )                                                                                           |
+---------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Plane<class_Plane>` | :ref:`Plane<class_Plane_constructor_Plane>`\ (\ a\: :ref:`float<class_float>`, b\: :ref:`float<class_float>`, c\: :ref:`float<class_float>`, d\: :ref:`float<class_float>`\ ) |
+---------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Plane<class_Plane>` | :ref:`Plane<class_Plane_constructor_Plane>`\ (\ normal\: :ref:`Vector3<class_Vector3>`\ )                                                                                     |
+---------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Plane<class_Plane>` | :ref:`Plane<class_Plane_constructor_Plane>`\ (\ normal\: :ref:`Vector3<class_Vector3>`, d\: :ref:`float<class_float>`\ )                                                      |
+---------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Plane<class_Plane>` | :ref:`Plane<class_Plane_constructor_Plane>`\ (\ normal\: :ref:`Vector3<class_Vector3>`, point\: :ref:`Vector3<class_Vector3>`\ )                                              |
+---------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Plane<class_Plane>` | :ref:`Plane<class_Plane_constructor_Plane>`\ (\ point1\: :ref:`Vector3<class_Vector3>`, point2\: :ref:`Vector3<class_Vector3>`, point3\: :ref:`Vector3<class_Vector3>`\ )     |
+---------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```




## Methods




```text
+-------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`     | :ref:`distance_to<class_Plane_method_distance_to>`\ (\ point\: :ref:`Vector3<class_Vector3>`\ ) |const|                                                  |
+-------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>` | :ref:`get_center<class_Plane_method_get_center>`\ (\ ) |const|                                                                                           |
+-------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`       | :ref:`has_point<class_Plane_method_has_point>`\ (\ point\: :ref:`Vector3<class_Vector3>`, tolerance\: :ref:`float<class_float>` = 1e-05\ ) |const|       |
+-------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>` | :ref:`intersect_3<class_Plane_method_intersect_3>`\ (\ b\: :ref:`Plane<class_Plane>`, c\: :ref:`Plane<class_Plane>`\ ) |const|                           |
+-------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>` | :ref:`intersects_ray<class_Plane_method_intersects_ray>`\ (\ from\: :ref:`Vector3<class_Vector3>`, dir\: :ref:`Vector3<class_Vector3>`\ ) |const|        |
+-------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>` | :ref:`intersects_segment<class_Plane_method_intersects_segment>`\ (\ from\: :ref:`Vector3<class_Vector3>`, to\: :ref:`Vector3<class_Vector3>`\ ) |const| |
+-------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`       | :ref:`is_equal_approx<class_Plane_method_is_equal_approx>`\ (\ to_plane\: :ref:`Plane<class_Plane>`\ ) |const|                                           |
+-------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`       | :ref:`is_finite<class_Plane_method_is_finite>`\ (\ ) |const|                                                                                             |
+-------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`       | :ref:`is_point_over<class_Plane_method_is_point_over>`\ (\ point\: :ref:`Vector3<class_Vector3>`\ ) |const|                                              |
+-------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Plane<class_Plane>`     | :ref:`normalized<class_Plane_method_normalized>`\ (\ ) |const|                                                                                           |
+-------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>` | :ref:`project<class_Plane_method_project>`\ (\ point\: :ref:`Vector3<class_Vector3>`\ ) |const|                                                          |
+-------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------+
```




## Operators




```text
+---------------------------+--------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | :ref:`operator !=<class_Plane_operator_neq_Plane>`\ (\ right\: :ref:`Plane<class_Plane>`\ )                  |
+---------------------------+--------------------------------------------------------------------------------------------------------------+
| :ref:`Plane<class_Plane>` | :ref:`operator *<class_Plane_operator_mul_Transform3D>`\ (\ right\: :ref:`Transform3D<class_Transform3D>`\ ) |
+---------------------------+--------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | :ref:`operator ==<class_Plane_operator_eq_Plane>`\ (\ right\: :ref:`Plane<class_Plane>`\ )                   |
+---------------------------+--------------------------------------------------------------------------------------------------------------+
| :ref:`Plane<class_Plane>` | :ref:`operator unary+<class_Plane_operator_unplus>`\ (\ )                                                    |
+---------------------------+--------------------------------------------------------------------------------------------------------------+
| :ref:`Plane<class_Plane>` | :ref:`operator unary-<class_Plane_operator_unminus>`\ (\ )                                                   |
+---------------------------+--------------------------------------------------------------------------------------------------------------+
```



----



## Constants




**PLANE_YZ** = `Plane(1, 0, 0, 0)` `🔗`

A plane that extends in the Y and Z axes (normal vector points +X).



**PLANE_XZ** = `Plane(0, 1, 0, 0)` `🔗`

A plane that extends in the X and Z axes (normal vector points +Y).



**PLANE_XY** = `Plane(0, 0, 1, 0)` `🔗`

A plane that extends in the X and Y axes (normal vector points +Z).


----



## Property Descriptions





The distance from the origin to the plane, expressed in terms of `normal` (according to its direction and magnitude). Actual absolute distance from the origin to the plane can be calculated as `abs(d) / normal.length()` (if `normal` has zero length then this **Plane** does not represent a valid plane).

In the scalar equation of the plane `ax + by + cz = d`, this is `d`, while the `(a, b, c)` coordinates are represented by the `normal` property.


----




The normal of the plane, typically a unit vector. Shouldn't be a zero vector as **Plane** with such `normal` does not represent a valid plane.

In the scalar equation of the plane `ax + by + cz = d`, this is the vector `(a, b, c)`, where `d` is the `d` property.


----




The X component of the plane's `normal` vector.


----




The Y component of the plane's `normal` vector.


----




The Z component of the plane's `normal` vector.


----



## Constructor Descriptions





Constructs a default-initialized **Plane** with all components set to `0`.


----



Constructs a **Plane** as a copy of the given **Plane**.


----



Creates a plane from the four parameters. The three components of the resulting plane's `normal` are `a`, `b` and `c`, and the plane has a distance of `d` from the origin.


----



Creates a plane from the normal vector. The plane will intersect the origin.

The `normal` of the plane must be a unit vector.


----



Creates a plane from the normal vector and the plane's distance from the origin.

The `normal` of the plane must be a unit vector.


----



Creates a plane from the normal vector and a point on the plane.

The `normal` of the plane must be a unit vector.


----



Creates a plane from the three points, given in clockwise order.


----



## Method Descriptions





Returns the shortest distance from the plane to the position `point`. If the point is above the plane, the distance will be positive. If below, the distance will be negative.


----




Returns the center of the plane.


----




Returns `true` if `point` is inside the plane. Comparison uses a custom minimum `tolerance` threshold.


----




Returns the intersection point of the three planes `b`, `c` and this plane. If no intersection is found, `null` is returned.


----




Returns the intersection point of a ray consisting of the position `from` and the direction normal `dir` with this plane. If no intersection is found, `null` is returned.


----




Returns the intersection point of a segment from position `from` to position `to` with this plane. If no intersection is found, `null` is returned.


----




Returns `true` if this plane and `to_plane` are approximately equal, by running [@GlobalScope.is_equal_approx()](class_@globalscope.md) on each component.


----




Returns `true` if this plane is finite, by calling [@GlobalScope.is_finite()](class_@globalscope.md) on each component.


----




Returns `true` if `point` is located above the plane.


----




Returns a copy of the plane, with normalized `normal` (so it's a unit vector). Returns `Plane(0, 0, 0, 0)` if `normal` can't be normalized (it has zero length).


----




Returns the orthogonal projection of `point` into a point in the plane.


----



## Operator Descriptions





Returns `true` if the planes are not equal.

**Note:** Due to floating-point precision errors, consider using `is_equal_approx()` instead, which is more reliable.


----




Inversely transforms (multiplies) the **Plane** by the given [Transform3D](class_transform3d.md) transformation matrix.

\ `plane * transform` is equivalent to `transform.affine_inverse() * plane`. See [Transform3D.affine_inverse()](class_transform3d.md).


----




Returns `true` if the planes are exactly equal.

**Note:** Due to floating-point precision errors, consider using `is_equal_approx()` instead, which is more reliable.


----




Returns the same value as if the `+` was not there. Unary `+` does nothing, but sometimes it can make your code more readable.


----




Returns the negative value of the **Plane**. This is the same as writing `Plane(-p.normal, -p.d)`. This operation flips the direction of the normal vector and also flips the distance value, resulting in a Plane that is in the same place, but facing the opposite direction.

Related: [Mathematics hub](../../Topic%20Hubs/Mathematics.md) · [Library index](../../INDEX.md) · [float](class_float.md) · [Vector3](class_vector3.md) · [bool](class_bool.md) · [Variant](class_variant.md) · [Transform3D](class_transform3d.md) · [@GlobalScope](class_@globalscope.md)
