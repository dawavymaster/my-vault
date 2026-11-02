---
title: "Godot 4.7 - float"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_float.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_float.rst) · [Unmodified local source](../../Source%20Files/classes/class_float.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# float


A built-in type for floating-point numbers.



## Description


The **float** built-in type is a 64-bit double-precision floating-point number, equivalent to `double` in C++. This type has 14 reliable decimal digits of precision. The maximum value of **float** is approximately `1.79769e308`, and the minimum is approximately `-1.79769e308`.

Many methods and properties in the engine use 32-bit single-precision floating-point numbers instead, equivalent to `float` in C++, which have 6 reliable decimal digits of precision. For data structures such as [Vector2](class_vector2.md) and [Vector3](class_vector3.md), Godot uses 32-bit floating-point numbers by default, but it can be changed to use 64-bit doubles if Godot is compiled with the `precision=double` option.

Math done using the **float** type is not guaranteed to be exact and will often result in small errors. You should usually use the [@GlobalScope.is_equal_approx()](class_@globalscope.md) and [@GlobalScope.is_zero_approx()](class_@globalscope.md) methods instead of `==` to compare **float** values for equality.

**Note:** In a boolean context, a **float** will evaluate to `false` if it's exactly equal to `0.0`, and to `true` otherwise.



## Tutorials


- [Wikipedia: Double-precision floating-point format](https://en.wikipedia.org/wiki/Double-precision_floating-point_format)

- [Wikipedia: Single-precision floating-point format](https://en.wikipedia.org/wiki/Single-precision_floating-point_format)



## Constructors




```text
+---------------------------+---------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`float<class_float_constructor_float>`\ (\ )                                     |
+---------------------------+---------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`float<class_float_constructor_float>`\ (\ from\: :ref:`float<class_float>`\ )   |
+---------------------------+---------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`float<class_float_constructor_float>`\ (\ from\: :ref:`String<class_String>`\ ) |
+---------------------------+---------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`float<class_float_constructor_float>`\ (\ from\: :ref:`bool<class_bool>`\ )     |
+---------------------------+---------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`float<class_float_constructor_float>`\ (\ from\: :ref:`int<class_int>`\ )       |
+---------------------------+---------------------------------------------------------------------------------------+
```




## Operators




```text
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator !=<class_float_operator_neq_float>`\ (\ right\: :ref:`float<class_float>`\ )               |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator !=<class_float_operator_neq_int>`\ (\ right\: :ref:`int<class_int>`\ )                     |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`Color<class_Color>`           | :ref:`operator *<class_float_operator_mul_Color>`\ (\ right\: :ref:`Color<class_Color>`\ )                |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`Quaternion<class_Quaternion>` | :ref:`operator *<class_float_operator_mul_Quaternion>`\ (\ right\: :ref:`Quaternion<class_Quaternion>`\ ) |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`       | :ref:`operator *<class_float_operator_mul_Vector2>`\ (\ right\: :ref:`Vector2<class_Vector2>`\ )          |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`       | :ref:`operator *<class_float_operator_mul_Vector2i>`\ (\ right\: :ref:`Vector2i<class_Vector2i>`\ )       |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`       | :ref:`operator *<class_float_operator_mul_Vector3>`\ (\ right\: :ref:`Vector3<class_Vector3>`\ )          |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`       | :ref:`operator *<class_float_operator_mul_Vector3i>`\ (\ right\: :ref:`Vector3i<class_Vector3i>`\ )       |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`Vector4<class_Vector4>`       | :ref:`operator *<class_float_operator_mul_Vector4>`\ (\ right\: :ref:`Vector4<class_Vector4>`\ )          |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`Vector4<class_Vector4>`       | :ref:`operator *<class_float_operator_mul_Vector4i>`\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ )       |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`operator *<class_float_operator_mul_float>`\ (\ right\: :ref:`float<class_float>`\ )                |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`operator *<class_float_operator_mul_int>`\ (\ right\: :ref:`int<class_int>`\ )                      |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`operator **<class_float_operator_pow_float>`\ (\ right\: :ref:`float<class_float>`\ )               |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`operator **<class_float_operator_pow_int>`\ (\ right\: :ref:`int<class_int>`\ )                     |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`operator +<class_float_operator_sum_float>`\ (\ right\: :ref:`float<class_float>`\ )                |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`operator +<class_float_operator_sum_int>`\ (\ right\: :ref:`int<class_int>`\ )                      |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`operator -<class_float_operator_dif_float>`\ (\ right\: :ref:`float<class_float>`\ )                |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`operator -<class_float_operator_dif_int>`\ (\ right\: :ref:`int<class_int>`\ )                      |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`operator /<class_float_operator_div_float>`\ (\ right\: :ref:`float<class_float>`\ )                |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`operator /<class_float_operator_div_int>`\ (\ right\: :ref:`int<class_int>`\ )                      |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator \<<class_float_operator_lt_float>`\ (\ right\: :ref:`float<class_float>`\ )                |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator \<<class_float_operator_lt_int>`\ (\ right\: :ref:`int<class_int>`\ )                      |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator \<=<class_float_operator_lte_float>`\ (\ right\: :ref:`float<class_float>`\ )              |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator \<=<class_float_operator_lte_int>`\ (\ right\: :ref:`int<class_int>`\ )                    |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator ==<class_float_operator_eq_float>`\ (\ right\: :ref:`float<class_float>`\ )                |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator ==<class_float_operator_eq_int>`\ (\ right\: :ref:`int<class_int>`\ )                      |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator ><class_float_operator_gt_float>`\ (\ right\: :ref:`float<class_float>`\ )                 |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator ><class_float_operator_gt_int>`\ (\ right\: :ref:`int<class_int>`\ )                       |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator >=<class_float_operator_gte_float>`\ (\ right\: :ref:`float<class_float>`\ )               |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator >=<class_float_operator_gte_int>`\ (\ right\: :ref:`int<class_int>`\ )                     |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`operator unary+<class_float_operator_unplus>`\ (\ )                                                 |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`operator unary-<class_float_operator_unminus>`\ (\ )                                                |
+-------------------------------------+-----------------------------------------------------------------------------------------------------------+
```



----



## Constructor Descriptions





Constructs a default-initialized **float** set to `0.0`.


----



Constructs a **float** as a copy of the given **float**.


----



Converts a [String](class_string.md) to a **float**, following the same rules as [String.to_float()](class_string.md).


----



Cast a [bool](class_bool.md) value to a floating-point value, `float(true)` will be equal to 1.0 and `float(false)` will be equal to 0.0.


----



Cast an [int](class_int.md) value to a floating-point value, `float(1)` will be equal to `1.0`.


----



## Operator Descriptions





Returns `true` if two floats are different from each other.

**Note:** [@GDScript.NAN](class_@gdscript.md) doesn't behave the same as other numbers. Therefore, the results from this operator may not be accurate if NaNs are included.


----




Returns `true` if the integer has different value than the float.


----




Multiplies each component of the [Color](class_color.md), including the alpha, by the given **float**.


```text
print(1.5 * Color(0.5, 0.5, 0.5)) # Prints (0.75, 0.75, 0.75, 1.5)
```


----




Multiplies each component of the [Quaternion](class_quaternion.md) by the given **float**. This operation is not meaningful on its own, but it can be used as a part of a larger expression.


----




Multiplies each component of the [Vector2](class_vector2.md) by the given **float**.


```text
print(2.5 * Vector2(1, 3)) # Prints (2.5, 7.5)
```


----




Multiplies each component of the [Vector2i](class_vector2i.md) by the given **float**. Returns a [Vector2](class_vector2.md).


```text
print(0.9 * Vector2i(10, 15)) # Prints (9.0, 13.5)
```


----




Multiplies each component of the [Vector3](class_vector3.md) by the given **float**.


----




Multiplies each component of the [Vector3i](class_vector3i.md) by the given **float**. Returns a [Vector3](class_vector3.md).


```text
print(0.9 * Vector3i(10, 15, 20)) # Prints (9.0, 13.5, 18.0)
```


----




Multiplies each component of the [Vector4](class_vector4.md) by the given **float**.


----




Multiplies each component of the [Vector4i](class_vector4i.md) by the given **float**. Returns a [Vector4](class_vector4.md).


```text
print(0.9 * Vector4i(10, 15, 20, -10)) # Prints (9.0, 13.5, 18.0, -9.0)
```


----




Multiplies two **float**\ s.


----




Multiplies a **float** and an [int](class_int.md). The result is a **float**.


----




Raises a **float** to a power of a **float**.


```text
print(39.0625**0.25) # 2.5
```


----




Raises a **float** to a power of an [int](class_int.md). The result is a **float**.


```text
print(0.9**3) # 0.729
```


----




Adds two floats.


----




Adds a **float** and an [int](class_int.md). The result is a **float**.


----




Subtracts a float from a float.


----




Subtracts an [int](class_int.md) from a **float**. The result is a **float**.


----




Divides two floats.


----




Divides a **float** by an [int](class_int.md). The result is a **float**.


----




Returns `true` if the left float is less than the right one.

**Note:** [@GDScript.NAN](class_@gdscript.md) doesn't behave the same as other numbers. Therefore, the results from this operator may not be accurate if NaNs are included.


----




Returns `true` if this **float** is less than the given [int](class_int.md).


----




Returns `true` if the left float is less than or equal to the right one.

**Note:** [@GDScript.NAN](class_@gdscript.md) doesn't behave the same as other numbers. Therefore, the results from this operator may not be accurate if NaNs are included.


----




Returns `true` if this **float** is less than or equal to the given [int](class_int.md).


----




Returns `true` if both floats are exactly equal.

**Note:** Due to floating-point precision errors, consider using [@GlobalScope.is_equal_approx()](class_@globalscope.md) or [@GlobalScope.is_zero_approx()](class_@globalscope.md) instead, which are more reliable.

**Note:** [@GDScript.NAN](class_@gdscript.md) doesn't behave the same as other numbers. Therefore, the results from this operator may not be accurate if NaNs are included.


----




Returns `true` if the **float** and the given [int](class_int.md) are equal.


----




Returns `true` if the left float is greater than the right one.

**Note:** [@GDScript.NAN](class_@gdscript.md) doesn't behave the same as other numbers. Therefore, the results from this operator may not be accurate if NaNs are included.


----




Returns `true` if this **float** is greater than the given [int](class_int.md).


----




Returns `true` if the left float is greater than or equal to the right one.

**Note:** [@GDScript.NAN](class_@gdscript.md) doesn't behave the same as other numbers. Therefore, the results from this operator may not be accurate if NaNs are included.


----




Returns `true` if this **float** is greater than or equal to the given [int](class_int.md).


----




Returns the same value as if the `+` was not there. Unary `+` does nothing, but sometimes it can make your code more readable.


----




Returns the negative value of the **float**. If positive, turns the number negative. If negative, turns the number positive. With floats, the number zero can be either positive or negative.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Vector2](class_vector2.md) · [Vector3](class_vector3.md) · [@GlobalScope](class_@globalscope.md) · [String](class_string.md) · [bool](class_bool.md) · [int](class_int.md) · [Color](class_color.md) · [Quaternion](class_quaternion.md) · [Vector2i](class_vector2i.md) · [Vector3i](class_vector3i.md) · [Vector4](class_vector4.md) · [Vector4i](class_vector4i.md) · [@GDScript](class_@gdscript.md)
