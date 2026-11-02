---
title: "Godot 4.7 - int"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_int.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_int.rst) · [Unmodified local source](../../Source%20Files/classes/class_int.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# int


A built-in type for integers.



## Description


Signed 64-bit integer type. This means that it can take values from `-2^63` to `2^63 - 1`, i.e. from `-9223372036854775808` to `9223372036854775807`. When it exceeds these bounds, it will wrap around.

**int**\ s can be automatically converted to [float](class_float.md)\ s when necessary, for example when passing them as arguments in functions. The [float](class_float.md) will be as close to the original integer as possible.

Likewise, [float](class_float.md)\ s can be automatically converted into **int**\ s. This will truncate the [float](class_float.md), discarding anything after the floating-point.

**Note:** In a boolean context, an **int** will evaluate to `false` if it equals `0`, and to `true` otherwise.




```gdscript
var x: int = 1 # x is 1
x = 4.2 # x is 4, because 4.2 gets truncated
var max_int = 9223372036854775807 # Biggest value an int can store
max_int += 1 # max_int is -9223372036854775808, because it wrapped around
```


```csharp
int x = 1; // x is 1
x = (int)4.2; // x is 4, because 4.2 gets truncated
// We use long below, because GDScript's int is 64-bit while C#'s int is 32-bit.
long maxLong = 9223372036854775807; // Biggest value a long can store
maxLong++; // maxLong is now -9223372036854775808, because it wrapped around.

// Alternatively with C#'s 32-bit int type, which has a smaller maximum value.
int maxInt = 2147483647; // Biggest value an int can store
maxInt++; // maxInt is now -2147483648, because it wrapped around
```

You can use the `0b` literal for binary representation, the `0x` literal for hexadecimal representation, and the `_` symbol to separate long numbers and improve readability.




```gdscript
var x = 0b1001 # x is 9
var y = 0xF5 # y is 245
var z = 10_000_000 # z is 10000000
```


```csharp
int x = 0b1001; // x is 9
int y = 0xF5; // y is 245
int z = 10_000_000; // z is 10000000
```



## Constructors




```text
+-----------------------+---------------------------------------------------------------------------------+
| :ref:`int<class_int>` | :ref:`int<class_int_constructor_int>`\ (\ )                                     |
+-----------------------+---------------------------------------------------------------------------------+
| :ref:`int<class_int>` | :ref:`int<class_int_constructor_int>`\ (\ from\: :ref:`int<class_int>`\ )       |
+-----------------------+---------------------------------------------------------------------------------+
| :ref:`int<class_int>` | :ref:`int<class_int_constructor_int>`\ (\ from\: :ref:`String<class_String>`\ ) |
+-----------------------+---------------------------------------------------------------------------------+
| :ref:`int<class_int>` | :ref:`int<class_int_constructor_int>`\ (\ from\: :ref:`bool<class_bool>`\ )     |
+-----------------------+---------------------------------------------------------------------------------+
| :ref:`int<class_int>` | :ref:`int<class_int_constructor_int>`\ (\ from\: :ref:`float<class_float>`\ )   |
+-----------------------+---------------------------------------------------------------------------------+
```




## Operators




```text
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator !=<class_int_operator_neq_float>`\ (\ right\: :ref:`float<class_float>`\ )               |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator !=<class_int_operator_neq_int>`\ (\ right\: :ref:`int<class_int>`\ )                     |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`               | :ref:`operator %<class_int_operator_mod_int>`\ (\ right\: :ref:`int<class_int>`\ )                      |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`               | :ref:`operator &<class_int_operator_bwand_int>`\ (\ right\: :ref:`int<class_int>`\ )                    |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`Color<class_Color>`           | :ref:`operator *<class_int_operator_mul_Color>`\ (\ right\: :ref:`Color<class_Color>`\ )                |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`Quaternion<class_Quaternion>` | :ref:`operator *<class_int_operator_mul_Quaternion>`\ (\ right\: :ref:`Quaternion<class_Quaternion>`\ ) |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`       | :ref:`operator *<class_int_operator_mul_Vector2>`\ (\ right\: :ref:`Vector2<class_Vector2>`\ )          |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`Vector2i<class_Vector2i>`     | :ref:`operator *<class_int_operator_mul_Vector2i>`\ (\ right\: :ref:`Vector2i<class_Vector2i>`\ )       |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`       | :ref:`operator *<class_int_operator_mul_Vector3>`\ (\ right\: :ref:`Vector3<class_Vector3>`\ )          |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`Vector3i<class_Vector3i>`     | :ref:`operator *<class_int_operator_mul_Vector3i>`\ (\ right\: :ref:`Vector3i<class_Vector3i>`\ )       |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`Vector4<class_Vector4>`       | :ref:`operator *<class_int_operator_mul_Vector4>`\ (\ right\: :ref:`Vector4<class_Vector4>`\ )          |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`Vector4i<class_Vector4i>`     | :ref:`operator *<class_int_operator_mul_Vector4i>`\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ )       |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`operator *<class_int_operator_mul_float>`\ (\ right\: :ref:`float<class_float>`\ )                |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`               | :ref:`operator *<class_int_operator_mul_int>`\ (\ right\: :ref:`int<class_int>`\ )                      |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`operator **<class_int_operator_pow_float>`\ (\ right\: :ref:`float<class_float>`\ )               |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`               | :ref:`operator **<class_int_operator_pow_int>`\ (\ right\: :ref:`int<class_int>`\ )                     |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`operator +<class_int_operator_sum_float>`\ (\ right\: :ref:`float<class_float>`\ )                |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`               | :ref:`operator +<class_int_operator_sum_int>`\ (\ right\: :ref:`int<class_int>`\ )                      |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`operator -<class_int_operator_dif_float>`\ (\ right\: :ref:`float<class_float>`\ )                |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`               | :ref:`operator -<class_int_operator_dif_int>`\ (\ right\: :ref:`int<class_int>`\ )                      |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`operator /<class_int_operator_div_float>`\ (\ right\: :ref:`float<class_float>`\ )                |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`               | :ref:`operator /<class_int_operator_div_int>`\ (\ right\: :ref:`int<class_int>`\ )                      |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator \<<class_int_operator_lt_float>`\ (\ right\: :ref:`float<class_float>`\ )                |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator \<<class_int_operator_lt_int>`\ (\ right\: :ref:`int<class_int>`\ )                      |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`               | :ref:`operator \<\<<class_int_operator_bwsl_int>`\ (\ right\: :ref:`int<class_int>`\ )                  |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator \<=<class_int_operator_lte_float>`\ (\ right\: :ref:`float<class_float>`\ )              |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator \<=<class_int_operator_lte_int>`\ (\ right\: :ref:`int<class_int>`\ )                    |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator ==<class_int_operator_eq_float>`\ (\ right\: :ref:`float<class_float>`\ )                |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator ==<class_int_operator_eq_int>`\ (\ right\: :ref:`int<class_int>`\ )                      |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator ><class_int_operator_gt_float>`\ (\ right\: :ref:`float<class_float>`\ )                 |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator ><class_int_operator_gt_int>`\ (\ right\: :ref:`int<class_int>`\ )                       |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator >=<class_int_operator_gte_float>`\ (\ right\: :ref:`float<class_float>`\ )               |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`operator >=<class_int_operator_gte_int>`\ (\ right\: :ref:`int<class_int>`\ )                     |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`               | :ref:`operator >><class_int_operator_bwsr_int>`\ (\ right\: :ref:`int<class_int>`\ )                    |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`               | :ref:`operator ^<class_int_operator_bwxor_int>`\ (\ right\: :ref:`int<class_int>`\ )                    |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`               | :ref:`operator unary+<class_int_operator_unplus>`\ (\ )                                                 |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`               | :ref:`operator unary-<class_int_operator_unminus>`\ (\ )                                                |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`               | :ref:`operator |<class_int_operator_bwor_int>`\ (\ right\: :ref:`int<class_int>`\ )                     |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`               | :ref:`operator ~<class_int_operator_bwnot>`\ (\ )                                                       |
+-------------------------------------+---------------------------------------------------------------------------------------------------------+
```



----



## Constructor Descriptions





Constructs an **int** set to `0`.


----



Constructs an **int** as a copy of the given **int**.


----



Constructs a new **int** from a [String](class_string.md), following the same rules as [String.to_int()](class_string.md).


----



Constructs a new **int** from a [bool](class_bool.md). `true` is converted to `1` and `false` is converted to `0`.


----



Constructs a new **int** from a [float](class_float.md). This will truncate the [float](class_float.md), discarding anything after the floating point.


----



## Operator Descriptions





Returns `true` if the **int** is not equivalent to the [float](class_float.md).


----




Returns `true` if the **int**\ s are not equal.


----




Returns the remainder after dividing two **int**\ s. Uses truncated division, which returns a negative number if the dividend is negative. If this is not desired, consider using [@GlobalScope.posmod()](class_@globalscope.md).


```text
print(6 % 2) # Prints 0
print(11 % 4) # Prints 3
print(-5 % 3) # Prints -2
```


----




Performs the bitwise `AND` operation.


```text
print(0b1100 & 0b1010) # Prints 8 (binary 1000)
```

This is useful for retrieving binary flags from a variable.


```text
var flags = 0b101
# Check if the first or second bit are enabled.
if flags & 0b011:
    do_stuff() # This line will run.
```


----




Multiplies each component of the [Color](class_color.md) by the **int**.


----




Multiplies each component of the [Quaternion](class_quaternion.md) by the **int**. This operation is not meaningful on its own, but it can be used as a part of a larger expression.


----




Multiplies each component of the [Vector2](class_vector2.md) by the **int**.


```text
print(2 * Vector2(1, 4)) # Prints (2, 8)
```


----




Multiplies each component of the [Vector2i](class_vector2i.md) by the **int**.


----




Multiplies each component of the [Vector3](class_vector3.md) by the **int**.


----




Multiplies each component of the [Vector3i](class_vector3i.md) by the **int**.


----




Multiplies each component of the [Vector4](class_vector4.md) by the **int**.


----




Multiplies each component of the [Vector4i](class_vector4i.md) by the **int**.


----




Multiplies the [float](class_float.md) by the **int**. The result is a [float](class_float.md).


----




Multiplies the two **int**\ s.


----




Raises an **int** to a power of a [float](class_float.md). The result is a [float](class_float.md).


```text
print(2 ** 0.5) # Prints 1.4142135623731
```


----




Raises the left **int** to a power of the right **int**.


```text
print(3 ** 4) # Prints 81
```


----




Adds the **int** and the [float](class_float.md). The result is a [float](class_float.md).


----




Adds the two **int**\ s.


----




Subtracts the [float](class_float.md) from the **int**. The result is a [float](class_float.md).


----




Subtracts the two **int**\ s.


----




Divides the **int** by the [float](class_float.md). The result is a [float](class_float.md).


```text
print(10 / 3.0) # Prints 3.33333333333333
```


----




Divides the two **int**\ s. The result is an **int**. This will truncate the [float](class_float.md), discarding anything after the floating point.


```text
print(6 / 2) # Prints 3
print(5 / 3) # Prints 1
```


----




Returns `true` if the **int** is less than the [float](class_float.md).


----




Returns `true` if the left **int** is less than the right **int**.


----




Performs the bitwise shift left operation. Effectively the same as multiplying by a power of 2.


```text
print(0b1010 << 1) # Prints 20 (binary 10100)
print(0b1010 << 3) # Prints 80 (binary 1010000)
```


----




Returns `true` if the **int** is less than or equal to the [float](class_float.md).


----




Returns `true` if the left **int** is less than or equal to the right **int**.


----




Returns `true` if the **int** is equal to the [float](class_float.md).


----




Returns `true` if the two **int**\ s are equal.


----




Returns `true` if the **int** is greater than the [float](class_float.md).


----




Returns `true` if the left **int** is greater than the right **int**.


----




Returns `true` if the **int** is greater than or equal to the [float](class_float.md).


----




Returns `true` if the left **int** is greater than or equal to the right **int**.


----




Performs the bitwise shift right operation. Effectively the same as dividing by a power of 2.


```text
print(0b1010 >> 1) # Prints 5 (binary 101)
print(0b1010 >> 2) # Prints 2 (binary 10)
```


----




Performs the bitwise `XOR` operation.


```text
print(0b1100 ^ 0b1010) # Prints 6 (binary 110)
```


----




Returns the same value as if the `+` was not there. Unary `+` does nothing, but sometimes it can make your code more readable.


----




Returns the negated value of the **int**. If positive, turns the number negative. If negative, turns the number positive. If zero, does nothing.


----




Performs the bitwise `OR` operation.


```text
print(0b1100 | 0b1010) # Prints 14 (binary 1110)
```

This is useful for storing binary flags in a variable.


```text
var flags = 0
flags |= 0b101 # Turn the first and third bits on.
```


----




Performs the bitwise `NOT` operation on the **int**. Due to [2's complement](https://en.wikipedia.org/wiki/Two%27s_complement), it's effectively equal to `-(int + 1)`.


```text
print(~4) # Prints -5
print(~(-7)) # Prints 6
```

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [float](class_float.md) · [String](class_string.md) · [bool](class_bool.md) · [Color](class_color.md) · [Quaternion](class_quaternion.md) · [Vector2](class_vector2.md) · [Vector2i](class_vector2i.md) · [Vector3](class_vector3.md) · [Vector3i](class_vector3i.md) · [Vector4](class_vector4.md) · [Vector4i](class_vector4i.md) · [@GlobalScope](class_@globalscope.md)
