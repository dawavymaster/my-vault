---
title: "Godot 4.7 - VisualShaderNodeFloatFunc"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visualshadernodefloatfunc.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visualshadernodefloatfunc.rst) · [Unmodified local source](../../Source%20Files/classes/class_visualshadernodefloatfunc.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisualShaderNodeFloatFunc


**Inherits:** [VisualShaderNode](class_visualshadernode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A scalar floating-point function to be used within the visual shader graph.



## Description


Accept a floating-point scalar (`x`) to the input port and transform it according to `function`.



## Properties




```text
+----------------------------------------------------------+--------------------------------------------------------------------+--------+
| :ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` | :ref:`function<class_VisualShaderNodeFloatFunc_property_function>` | ``13`` |
+----------------------------------------------------------+--------------------------------------------------------------------+--------+
```



----



## Enumerations




enum **Function**: `🔗`




Returns the sine of the parameter. Translates to `sin(x)` in the Godot Shader Language.




Returns the cosine of the parameter. Translates to `cos(x)` in the Godot Shader Language.




Returns the tangent of the parameter. Translates to `tan(x)` in the Godot Shader Language.




Returns the arc-sine of the parameter. Translates to `asin(x)` in the Godot Shader Language.




Returns the arc-cosine of the parameter. Translates to `acos(x)` in the Godot Shader Language.




Returns the arc-tangent of the parameter. Translates to `atan(x)` in the Godot Shader Language.




Returns the hyperbolic sine of the parameter. Translates to `sinh(x)` in the Godot Shader Language.




Returns the hyperbolic cosine of the parameter. Translates to `cosh(x)` in the Godot Shader Language.




Returns the hyperbolic tangent of the parameter. Translates to `tanh(x)` in the Godot Shader Language.




Returns the natural logarithm of the parameter. Translates to `log(x)` in the Godot Shader Language.




Returns the natural exponentiation of the parameter. Translates to `exp(x)` in the Godot Shader Language.




Returns the square root of the parameter. Translates to `sqrt(x)` in the Godot Shader Language.




Returns the absolute value of the parameter. Translates to `abs(x)` in the Godot Shader Language.




Extracts the sign of the parameter. Translates to `sign(x)` in the Godot Shader Language.




Finds the nearest integer less than or equal to the parameter. Translates to `floor(x)` in the Godot Shader Language.




Finds the nearest integer to the parameter. Translates to `round(x)` in the Godot Shader Language.




Finds the nearest integer that is greater than or equal to the parameter. Translates to `ceil(x)` in the Godot Shader Language.




Computes the fractional part of the argument. Translates to `fract(x)` in the Godot Shader Language.




Clamps the value between `0.0` and `1.0` using `min(max(x, 0.0), 1.0)`.




Negates the `x` using `-(x)`.




Returns the arc-hyperbolic-cosine of the parameter. Translates to `acosh(x)` in the Godot Shader Language.




Returns the arc-hyperbolic-sine of the parameter. Translates to `asinh(x)` in the Godot Shader Language.




Returns the arc-hyperbolic-tangent of the parameter. Translates to `atanh(x)` in the Godot Shader Language.




Convert a quantity in radians to degrees. Translates to `degrees(x)` in the Godot Shader Language.




Returns 2 raised by the power of the parameter. Translates to `exp2(x)` in the Godot Shader Language.




Returns the inverse of the square root of the parameter. Translates to `inversesqrt(x)` in the Godot Shader Language.




Returns the base 2 logarithm of the parameter. Translates to `log2(x)` in the Godot Shader Language.




Convert a quantity in degrees to radians. Translates to `radians(x)` in the Godot Shader Language.




Finds reciprocal value of dividing 1 by `x` (i.e. `1 / x`).




Finds the nearest even integer to the parameter. Translates to `roundEven(x)` in the Godot Shader Language.




Returns a value equal to the nearest integer to `x` whose absolute value is not larger than the absolute value of `x`. Translates to `trunc(x)` in the Godot Shader Language.




Subtracts scalar `x` from 1 (i.e. `1 - x`).




Represents the size of the `Function` enum.


----



## Property Descriptions






- |void| **set_function**\ (\ value\: `Function`\ )
- `Function` **get_function**\ (\ )

A function to be applied to the scalar.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualShaderNode](class_visualshadernode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md)
