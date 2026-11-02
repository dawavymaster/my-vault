---
title: "Godot 4.7 - VisualShaderNodeDerivativeFunc"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visualshadernodederivativefunc.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visualshadernodederivativefunc.rst) · [Unmodified local source](../../Source%20Files/classes/class_visualshadernodederivativefunc.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisualShaderNodeDerivativeFunc


**Inherits:** [VisualShaderNode](class_visualshadernode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Calculates a derivative within the visual shader graph.



## Description


This node is only available in `Fragment` and `Light` visual shaders.



## Properties




```text
+-----------------------------------------------------------------+---------------------------------------------------------------------------+-------+
| :ref:`Function<enum_VisualShaderNodeDerivativeFunc_Function>`   | :ref:`function<class_VisualShaderNodeDerivativeFunc_property_function>`   | ``0`` |
+-----------------------------------------------------------------+---------------------------------------------------------------------------+-------+
| :ref:`OpType<enum_VisualShaderNodeDerivativeFunc_OpType>`       | :ref:`op_type<class_VisualShaderNodeDerivativeFunc_property_op_type>`     | ``0`` |
+-----------------------------------------------------------------+---------------------------------------------------------------------------+-------+
| :ref:`Precision<enum_VisualShaderNodeDerivativeFunc_Precision>` | :ref:`precision<class_VisualShaderNodeDerivativeFunc_property_precision>` | ``0`` |
+-----------------------------------------------------------------+---------------------------------------------------------------------------+-------+
```



----



## Enumerations




enum **OpType**: `🔗`




A floating-point scalar.




A 2D vector type.




A 3D vector type.




A 4D vector type.




Represents the size of the `OpType` enum.


----



enum **Function**: `🔗`




Sum of absolute derivative in `x` and `y`.




Derivative in `x` using local differencing.




Derivative in `y` using local differencing.




Represents the size of the `Function` enum.


----



enum **Precision**: `🔗`




No precision is specified, the GPU driver is allowed to use whatever level of precision it chooses. This is the default option and is equivalent to using `dFdx()` or `dFdy()` in text shaders.




The derivative will be calculated using the current fragment's neighbors (which may not include the current fragment). This tends to be faster than using `PRECISION_FINE`, but may not be suitable when more precision is needed. This is equivalent to using `dFdxCoarse()` or `dFdyCoarse()` in text shaders.




The derivative will be calculated using the current fragment and its immediate neighbors. This tends to be slower than using `PRECISION_COARSE`, but may be necessary when more precision is needed. This is equivalent to using `dFdxFine()` or `dFdyFine()` in text shaders.




Represents the size of the `Precision` enum.


----



## Property Descriptions






- |void| **set_function**\ (\ value\: `Function`\ )
- `Function` **get_function**\ (\ )

A derivative function type.


----





- |void| **set_op_type**\ (\ value\: `OpType`\ )
- `OpType` **get_op_type**\ (\ )

A type of operands and returned value.


----





- |void| **set_precision**\ (\ value\: `Precision`\ )
- `Precision` **get_precision**\ (\ )

Sets the level of precision to use for the derivative function. When using the Compatibility renderer, this setting has no effect.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualShaderNode](class_visualshadernode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md)
