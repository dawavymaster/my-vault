---
title: "Godot 4.7 - Transform3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "mathematics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_transform3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_transform3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_transform3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Transform3D


A 3×4 matrix representing a 3D transformation.



## Description


The **Transform3D** built-in [Variant](class_variant.md) type is a 3×4 matrix representing a transformation in 3D space. It contains a [Basis](class_basis.md), which on its own can represent rotation, scale, and shear. Additionally, combined with its own `origin`, the transform can also represent a translation.

For a general introduction, see the [Matrices and transforms](../tutorials/math/matrices_and_transforms.md) tutorial.

**Note:** Godot uses a [right-handed coordinate system](https://en.wikipedia.org/wiki/Right-hand_rule), which is a common standard. For directions, the convention for built-in types like [Camera3D](class_camera3d.md) is for -Z to point forward (+X is right, +Y is up, and +Z is back). Other objects may use different direction conventions. For more information, see the `3D asset direction conventions <../tutorials/assets_pipeline/importing_3d_scenes/model_export_considerations.html#d-asset-direction-conventions>`__ tutorial.

**Note:** In a boolean context, a Transform3D will evaluate to `false` if it's equal to `IDENTITY`. Otherwise, a Transform3D will always evaluate to `true`.


**Note:** 


	There are notable differences when using this API with C#. See [doc_c_sharp_differences](../tutorials/scripting/c_sharp/c_sharp_differences.md) for more information.



## Tutorials


- [Math documentation index](https://docs.godotengine.org/en/4.7/tutorials/math/index.html)

- [Matrices and transforms](../tutorials/math/matrices_and_transforms.md)

- [Using 3D transforms](../tutorials/3d/using_transforms.md)

- [Matrix Transform Demo](https://godotengine.org/asset-library/asset/2787)

- [3D Platformer Demo](https://godotengine.org/asset-library/asset/2748)

- [2.5D Game Demo](https://godotengine.org/asset-library/asset/2783)



## Properties




```text
+-------------------------------+--------------------------------------------------+--------------------------------------+
| :ref:`Basis<class_Basis>`     | :ref:`basis<class_Transform3D_property_basis>`   | ``Basis(1, 0, 0, 0, 1, 0, 0, 0, 1)`` |
+-------------------------------+--------------------------------------------------+--------------------------------------+
| :ref:`Vector3<class_Vector3>` | :ref:`origin<class_Transform3D_property_origin>` | ``Vector3(0, 0, 0)``                 |
+-------------------------------+--------------------------------------------------+--------------------------------------+
```




## Constructors




```text
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`Transform3D<class_Transform3D_constructor_Transform3D>`\ (\ )                                                                                                                                                                 |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`Transform3D<class_Transform3D_constructor_Transform3D>`\ (\ from\: :ref:`Transform3D<class_Transform3D>`\ )                                                                                                                   |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`Transform3D<class_Transform3D_constructor_Transform3D>`\ (\ basis\: :ref:`Basis<class_Basis>`, origin\: :ref:`Vector3<class_Vector3>`\ )                                                                                      |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`Transform3D<class_Transform3D_constructor_Transform3D>`\ (\ from\: :ref:`Projection<class_Projection>`\ )                                                                                                                     |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`Transform3D<class_Transform3D_constructor_Transform3D>`\ (\ x_axis\: :ref:`Vector3<class_Vector3>`, y_axis\: :ref:`Vector3<class_Vector3>`, z_axis\: :ref:`Vector3<class_Vector3>`, origin\: :ref:`Vector3<class_Vector3>`\ ) |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```




## Methods




```text
+---------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`affine_inverse<class_Transform3D_method_affine_inverse>`\ (\ ) |const|                                                                                                                                           |
+---------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`interpolate_with<class_Transform3D_method_interpolate_with>`\ (\ xform\: :ref:`Transform3D<class_Transform3D>`, weight\: :ref:`float<class_float>`\ ) |const|                                                    |
+---------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`inverse<class_Transform3D_method_inverse>`\ (\ ) |const|                                                                                                                                                         |
+---------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`               | :ref:`is_equal_approx<class_Transform3D_method_is_equal_approx>`\ (\ xform\: :ref:`Transform3D<class_Transform3D>`\ ) |const|                                                                                          |
+---------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`               | :ref:`is_finite<class_Transform3D_method_is_finite>`\ (\ ) |const|                                                                                                                                                     |
+---------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`looking_at<class_Transform3D_method_looking_at>`\ (\ target\: :ref:`Vector3<class_Vector3>`, up\: :ref:`Vector3<class_Vector3>` = Vector3(0, 1, 0), use_model_front\: :ref:`bool<class_bool>` = false\ ) |const| |
+---------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`orthonormalized<class_Transform3D_method_orthonormalized>`\ (\ ) |const|                                                                                                                                         |
+---------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`rotated<class_Transform3D_method_rotated>`\ (\ axis\: :ref:`Vector3<class_Vector3>`, angle\: :ref:`float<class_float>`\ ) |const|                                                                                |
+---------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`rotated_local<class_Transform3D_method_rotated_local>`\ (\ axis\: :ref:`Vector3<class_Vector3>`, angle\: :ref:`float<class_float>`\ ) |const|                                                                    |
+---------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`scaled<class_Transform3D_method_scaled>`\ (\ scale\: :ref:`Vector3<class_Vector3>`\ ) |const|                                                                                                                    |
+---------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`scaled_local<class_Transform3D_method_scaled_local>`\ (\ scale\: :ref:`Vector3<class_Vector3>`\ ) |const|                                                                                                        |
+---------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`translated<class_Transform3D_method_translated>`\ (\ offset\: :ref:`Vector3<class_Vector3>`\ ) |const|                                                                                                           |
+---------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`translated_local<class_Transform3D_method_translated_local>`\ (\ offset\: :ref:`Vector3<class_Vector3>`\ ) |const|                                                                                               |
+---------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```




## Operators




```text
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                             | :ref:`operator !=<class_Transform3D_operator_neq_Transform3D>`\ (\ right\: :ref:`Transform3D<class_Transform3D>`\ )                     |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AABB<class_AABB>`                             | :ref:`operator *<class_Transform3D_operator_mul_AABB>`\ (\ right\: :ref:`AABB<class_AABB>`\ )                                           |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedVector3Array<class_PackedVector3Array>` | :ref:`operator *<class_Transform3D_operator_mul_PackedVector3Array>`\ (\ right\: :ref:`PackedVector3Array<class_PackedVector3Array>`\ ) |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Plane<class_Plane>`                           | :ref:`operator *<class_Transform3D_operator_mul_Plane>`\ (\ right\: :ref:`Plane<class_Plane>`\ )                                        |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>`               | :ref:`operator *<class_Transform3D_operator_mul_Transform3D>`\ (\ right\: :ref:`Transform3D<class_Transform3D>`\ )                      |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                       | :ref:`operator *<class_Transform3D_operator_mul_Vector3>`\ (\ right\: :ref:`Vector3<class_Vector3>`\ )                                  |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>`               | :ref:`operator *<class_Transform3D_operator_mul_float>`\ (\ right\: :ref:`float<class_float>`\ )                                        |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>`               | :ref:`operator *<class_Transform3D_operator_mul_int>`\ (\ right\: :ref:`int<class_int>`\ )                                              |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>`               | :ref:`operator /<class_Transform3D_operator_div_float>`\ (\ right\: :ref:`float<class_float>`\ )                                        |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>`               | :ref:`operator /<class_Transform3D_operator_div_int>`\ (\ right\: :ref:`int<class_int>`\ )                                              |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                             | :ref:`operator ==<class_Transform3D_operator_eq_Transform3D>`\ (\ right\: :ref:`Transform3D<class_Transform3D>`\ )                      |
+-----------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Constants




**IDENTITY** = `Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)` `🔗`

The identity **Transform3D**. This is a transform with no translation, no rotation, and a scale of [Vector3.ONE](class_vector3.md). Its `basis` is equal to [Basis.IDENTITY](class_basis.md). This also means that:

- Its [Basis.x](class_basis.md) points right ([Vector3.RIGHT](class_vector3.md));

- Its [Basis.y](class_basis.md) points up ([Vector3.UP](class_vector3.md));

- Its [Basis.z](class_basis.md) points back ([Vector3.BACK](class_vector3.md)).


```text
var transform = Transform3D.IDENTITY
var basis = transform.basis
print("| X | Y | Z | Origin")
print("| %.f | %.f | %.f | %.f" % [basis.x.x, basis.y.x, basis.z.x, transform.origin.x])
print("| %.f | %.f | %.f | %.f" % [basis.x.y, basis.y.y, basis.z.y, transform.origin.y])
print("| %.f | %.f | %.f | %.f" % [basis.x.z, basis.y.z, basis.z.z, transform.origin.z])
# Prints:
# | X | Y | Z | Origin
# | 1 | 0 | 0 | 0
# | 0 | 1 | 0 | 0
# | 0 | 0 | 1 | 0
```

If a [Vector3](class_vector3.md), an [AABB](class_aabb.md), a [Plane](class_plane.md), a [PackedVector3Array](class_packedvector3array.md), or another **Transform3D** is transformed (multiplied) by this constant, no transformation occurs.

**Note:** In GDScript, this constant is equivalent to creating a `Transform3D` without any arguments. It can be used to make your code clearer, and for consistency with C#.



**FLIP_X** = `Transform3D(-1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)` `🔗`

**Transform3D** with mirroring applied perpendicular to the YZ plane. Its `basis` is equal to [Basis.FLIP_X](class_basis.md).



**FLIP_Y** = `Transform3D(1, 0, 0, 0, -1, 0, 0, 0, 1, 0, 0, 0)` `🔗`

**Transform3D** with mirroring applied perpendicular to the XZ plane. Its `basis` is equal to [Basis.FLIP_Y](class_basis.md).



**FLIP_Z** = `Transform3D(1, 0, 0, 0, 1, 0, 0, 0, -1, 0, 0, 0)` `🔗`

**Transform3D** with mirroring applied perpendicular to the XY plane. Its `basis` is equal to [Basis.FLIP_Z](class_basis.md).


----



## Property Descriptions





The [Basis](class_basis.md) of this transform. It is composed by 3 axes ([Basis.x](class_basis.md), [Basis.y](class_basis.md), and [Basis.z](class_basis.md)). Together, these represent the transform's rotation, scale, and shear.


----




The translation offset of this transform. In 3D space, this can be seen as the position.


----



## Constructor Descriptions





Constructs a **Transform3D** identical to `IDENTITY`.

**Note:** In C#, this constructs a **Transform3D** with its `origin` and the components of its `basis` set to [Vector3.ZERO](class_vector3.md).


----



Constructs a **Transform3D** as a copy of the given **Transform3D**.


----



Constructs a **Transform3D** from a [Basis](class_basis.md) and [Vector3](class_vector3.md).


----



Constructs a **Transform3D** from a [Projection](class_projection.md). Because **Transform3D** is a 3×4 matrix and [Projection](class_projection.md) is a 4×4 matrix, this operation trims the last row of the projection matrix (`from.x.w`, `from.y.w`, `from.z.w`, and `from.w.w` are not included in the new transform).


----



Constructs a **Transform3D** from four [Vector3](class_vector3.md) values (also called matrix columns).

The first three arguments are the `basis`'s axes ([Basis.x](class_basis.md), [Basis.y](class_basis.md), and [Basis.z](class_basis.md)).


----



## Method Descriptions





Returns the inverted version of this transform. Unlike `inverse()`, this method works with almost any `basis`, including non-uniform ones, but is slower. See also [Basis.inverse()](class_basis.md).

**Note:** For this method to return correctly, the transform's `basis` needs to have a determinant that is not exactly `0.0` (see [Basis.determinant()](class_basis.md)).


----




Returns the result of the linear interpolation between this transform and `xform` by the given `weight`.

The `weight` should be between `0.0` and `1.0` (inclusive). Values outside this range are allowed and can be used to perform *extrapolation* instead.


----




Returns the [inverted version of this transform](https://en.wikipedia.org/wiki/Invertible_matrix). See also [Basis.inverse()](class_basis.md).

**Note:** For this method to return correctly, the transform's `basis` needs to be *orthonormal* (see `orthonormalized()`). That means the basis should only represent a rotation. If it does not, use `affine_inverse()` instead.


----




Returns `true` if this transform and `xform` are approximately equal, by running [@GlobalScope.is_equal_approx()](class_@globalscope.md) on each component.


----




Returns `true` if this transform is finite, by calling [@GlobalScope.is_finite()](class_@globalscope.md) on each component.


----




Returns a copy of this transform rotated so that the forward axis (-Z) points towards the `target` position.

The up axis (+Y) points as close to the `up` vector as possible while staying perpendicular to the forward axis. The resulting transform is orthonormalized. The existing rotation, scale, and skew information from the original transform is discarded. The `target` and `up` vectors cannot be zero, cannot be parallel to each other, and are defined in global/parent space.

If `use_model_front` is `true`, the +Z axis (asset front) is treated as forward (implies +X is left) and points toward the `target` position. By default, the -Z axis (camera forward) is treated as forward (implies +X is right).


----




Returns a copy of this transform with its `basis` orthonormalized. An orthonormal basis is both *orthogonal* (the axes are perpendicular to each other) and *normalized* (the axes have a length of `1.0`), which also means it can only represent a rotation. See also [Basis.orthonormalized()](class_basis.md).


----




Returns a copy of this transform rotated around the given `axis` by the given `angle` (in radians).

The `axis` must be a normalized vector (see [Vector3.normalized()](class_vector3.md)). If `angle` is positive, the basis is rotated counter-clockwise around the axis.

This method is an optimized version of multiplying the given transform `X` with a corresponding rotation transform `R` from the left, i.e., `R * X`.

This can be seen as transforming with respect to the global/parent frame.


----




Returns a copy of this transform rotated around the given `axis` by the given `angle` (in radians).

The `axis` must be a normalized vector in the transform's local coordinate system. For example, to rotate around the local X-axis, use [Vector3.RIGHT](class_vector3.md).

This method is an optimized version of multiplying the given transform `X` with a corresponding rotation transform `R` from the right, i.e., `X * R`.

This can be seen as transforming with respect to the local frame.


----




Returns a copy of this transform scaled by the given `scale` factor.

This method is an optimized version of multiplying the given transform `X` with a corresponding scaling transform `S` from the left, i.e., `S * X`.

This can be seen as transforming with respect to the global/parent frame.


----




Returns a copy of this transform scaled by the given `scale` factor.

This method is an optimized version of multiplying the given transform `X` with a corresponding scaling transform `S` from the right, i.e., `X * S`.

This can be seen as transforming with respect to the local frame.


----




Returns a copy of this transform translated by the given `offset`.

This method is an optimized version of multiplying the given transform `X` with a corresponding translation transform `T` from the left, i.e., `T * X`.

This can be seen as transforming with respect to the global/parent frame.


----




Returns a copy of this transform translated by the given `offset`.

This method is an optimized version of multiplying the given transform `X` with a corresponding translation transform `T` from the right, i.e., `X * T`.

This can be seen as transforming with respect to the local frame.


----



## Operator Descriptions





Returns `true` if the components of both transforms are not equal.

**Note:** Due to floating-point precision errors, consider using `is_equal_approx()` instead, which is more reliable.


----




Transforms (multiplies) the [AABB](class_aabb.md) by this transformation matrix.


----




Transforms (multiplies) every [Vector3](class_vector3.md) element of the given [PackedVector3Array](class_packedvector3array.md) by this transformation matrix.

On larger arrays, this operation is much faster than transforming each [Vector3](class_vector3.md) individually.


----




Transforms (multiplies) the [Plane](class_plane.md) by this transformation matrix.


----




Transforms (multiplies) this transform by the `right` transform.

This is the operation performed between parent and child [Node3D](class_node3d.md)\ s.

**Note:** If you need to only modify one attribute of this transform, consider using one of the following methods, instead:

- For translation, see `translated()` or `translated_local()`.

- For rotation, see `rotated()` or `rotated_local()`.

- For scale, see `scaled()` or `scaled_local()`.


----




Transforms (multiplies) the [Vector3](class_vector3.md) by this transformation matrix.


----




Multiplies all components of the **Transform3D** by the given [float](class_float.md), including the `origin`. This affects the transform's scale uniformly, scaling the `basis`.


----




Multiplies all components of the **Transform3D** by the given [int](class_int.md), including the `origin`. This affects the transform's scale uniformly, scaling the `basis`.


----




Divides all components of the **Transform3D** by the given [float](class_float.md), including the `origin`. This affects the transform's scale uniformly, scaling the `basis`.


----




Divides all components of the **Transform3D** by the given [int](class_int.md), including the `origin`. This affects the transform's scale uniformly, scaling the `basis`.


----




Returns `true` if the components of both transforms are exactly equal.

**Note:** Due to floating-point precision errors, consider using `is_equal_approx()` instead, which is more reliable.

Related: [Mathematics hub](../../Topic%20Hubs/Mathematics.md) · [Library index](../../INDEX.md) · [Variant](class_variant.md) · [Basis](class_basis.md) · [Camera3D](class_camera3d.md) · [C# API differences to GDScript](../tutorials/scripting/c_sharp/c_sharp_differences.md) · [Vector3](class_vector3.md) · [Projection](class_projection.md) · [float](class_float.md) · [bool](class_bool.md) · [AABB](class_aabb.md) · [PackedVector3Array](class_packedvector3array.md) · [Plane](class_plane.md) · [int](class_int.md) · [@GlobalScope](class_@globalscope.md) · [Node3D](class_node3d.md) · [Matrices and transforms](../tutorials/math/matrices_and_transforms.md) · [Using 3D transforms](../tutorials/3d/using_transforms.md)
