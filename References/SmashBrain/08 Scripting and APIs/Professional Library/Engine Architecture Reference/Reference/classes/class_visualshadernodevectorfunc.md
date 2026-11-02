---
title: "Godot 4.7 - VisualShaderNodeVectorFunc"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visualshadernodevectorfunc.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visualshadernodevectorfunc.rst) · [Unmodified local source](../../Source%20Files/classes/class_visualshadernodevectorfunc.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisualShaderNodeVectorFunc


**Inherits:** [VisualShaderNodeVectorBase](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodevectorbase.html) **<** [VisualShaderNode](class_visualshadernode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A vector function to be used within the visual shader graph.



## Description


A visual shader node able to perform different functions using vectors.



## Properties




```text
+-----------------------------------------------------------+---------------------------------------------------------------------+-------+
| :ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` | :ref:`function<class_VisualShaderNodeVectorFunc_property_function>` | ``0`` |
+-----------------------------------------------------------+---------------------------------------------------------------------+-------+
```



----



## Enumerations




enum **Function**: `🔗`




Normalizes the vector so that it has a length of `1` but points in the same direction.




Clamps the value between `0.0` and `1.0`.




Returns the opposite value of the parameter.




Returns `1/vector`.




Returns the absolute value of the parameter.




Returns the arc-cosine of the parameter.




Returns the inverse hyperbolic cosine of the parameter.




Returns the arc-sine of the parameter.




Returns the inverse hyperbolic sine of the parameter.




Returns the arc-tangent of the parameter.




Returns the inverse hyperbolic tangent of the parameter.




Finds the nearest integer that is greater than or equal to the parameter.




Returns the cosine of the parameter.




Returns the hyperbolic cosine of the parameter.




Converts a quantity in radians to degrees.




Base-e Exponential.




Base-2 Exponential.




Finds the nearest integer less than or equal to the parameter.




Computes the fractional part of the argument.




Returns the inverse of the square root of the parameter.




Natural logarithm.




Base-2 logarithm.




Converts a quantity in degrees to radians.




Finds the nearest integer to the parameter.




Finds the nearest even integer to the parameter.




Extracts the sign of the parameter, i.e. returns `-1` if the parameter is negative, `1` if it's positive and `0` otherwise.




Returns the sine of the parameter.




Returns the hyperbolic sine of the parameter.




Returns the square root of the parameter.




Returns the tangent of the parameter.




Returns the hyperbolic tangent of the parameter.




Returns a value equal to the nearest integer to the parameter whose absolute value is not larger than the absolute value of the parameter.




Returns `1.0 - vector`.




Represents the size of the `Function` enum.


----



## Property Descriptions






- |void| **set_function**\ (\ value\: `Function`\ )
- `Function` **get_function**\ (\ )

The function to be performed.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualShaderNode](class_visualshadernode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md)
