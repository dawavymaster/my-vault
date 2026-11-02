---
title: "Godot 4.7 - VisualShaderNodeFloatOp"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visualshadernodefloatop.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visualshadernodefloatop.rst) · [Unmodified local source](../../Source%20Files/classes/class_visualshadernodefloatop.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisualShaderNodeFloatOp


**Inherits:** [VisualShaderNode](class_visualshadernode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A floating-point scalar operator to be used within the visual shader graph.



## Description


Applies `operator` to two floating-point inputs: `a` and `b`.



## Properties




```text
+--------------------------------------------------------+------------------------------------------------------------------+-------+
| :ref:`Operator<enum_VisualShaderNodeFloatOp_Operator>` | :ref:`operator<class_VisualShaderNodeFloatOp_property_operator>` | ``0`` |
+--------------------------------------------------------+------------------------------------------------------------------+-------+
```



----



## Enumerations




enum **Operator**: `🔗`




Sums two numbers using `a + b`.




Subtracts two numbers using `a - b`.




Multiplies two numbers using `a * b`.




Divides two numbers using `a / b`.




Calculates the remainder of two numbers. Translates to `mod(a, b)` in the Godot Shader Language.




Raises the `a` to the power of `b`. Translates to `pow(a, b)` in the Godot Shader Language.




Returns the greater of two numbers. Translates to `max(a, b)` in the Godot Shader Language.




Returns the lesser of two numbers. Translates to `min(a, b)` in the Godot Shader Language.




Returns the arc-tangent of the parameters. Translates to `atan(a, b)` in the Godot Shader Language.




Generates a step function by comparing `b`\ (x) to `a`\ (edge). Returns 0.0 if `x` is smaller than `edge` and otherwise 1.0. Translates to `step(a, b)` in the Godot Shader Language.




Represents the size of the `Operator` enum.


----



## Property Descriptions






- |void| **set_operator**\ (\ value\: `Operator`\ )
- `Operator` **get_operator**\ (\ )

An operator to be applied to the inputs.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualShaderNode](class_visualshadernode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md)
