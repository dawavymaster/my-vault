---
title: "Godot 4.7 - VisualShaderNodeUIntOp"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visualshadernodeuintop.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visualshadernodeuintop.rst) · [Unmodified local source](../../Source%20Files/classes/class_visualshadernodeuintop.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisualShaderNodeUIntOp


**Inherits:** [VisualShaderNode](class_visualshadernode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

An unsigned integer scalar operator to be used within the visual shader graph.



## Description


Applies `operator` to two unsigned integer inputs: `a` and `b`.



## Properties




```text
+-------------------------------------------------------+-----------------------------------------------------------------+-------+
| :ref:`Operator<enum_VisualShaderNodeUIntOp_Operator>` | :ref:`operator<class_VisualShaderNodeUIntOp_property_operator>` | ``0`` |
+-------------------------------------------------------+-----------------------------------------------------------------+-------+
```



----



## Enumerations




enum **Operator**: `🔗`




Sums two numbers using `a + b`.




Subtracts two numbers using `a - b`.




Multiplies two numbers using `a * b`.




Divides two numbers using `a / b`.




Calculates the remainder of two numbers using `a % b`.




Returns the greater of two numbers. Translates to `max(a, b)` in the Godot Shader Language.




Returns the lesser of two numbers. Translates to `max(a, b)` in the Godot Shader Language.




Returns the result of bitwise `AND` operation on the integer. Translates to `a & b` in the Godot Shader Language.




Returns the result of bitwise `OR` operation for two integers. Translates to `a | b` in the Godot Shader Language.




Returns the result of bitwise `XOR` operation for two integers. Translates to `a ^ b` in the Godot Shader Language.




Returns the result of bitwise left shift operation on the integer. Translates to `a << b` in the Godot Shader Language.




Returns the result of bitwise right shift operation on the integer. Translates to `a >> b` in the Godot Shader Language.




Represents the size of the `Operator` enum.


----



## Property Descriptions






- |void| **set_operator**\ (\ value\: `Operator`\ )
- `Operator` **get_operator**\ (\ )

An operator to be applied to the inputs.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualShaderNode](class_visualshadernode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md)
