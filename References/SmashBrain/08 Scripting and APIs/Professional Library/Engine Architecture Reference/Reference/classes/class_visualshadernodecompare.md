---
title: "Godot 4.7 - VisualShaderNodeCompare"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visualshadernodecompare.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visualshadernodecompare.rst) · [Unmodified local source](../../Source%20Files/classes/class_visualshadernodecompare.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisualShaderNodeCompare


**Inherits:** [VisualShaderNode](class_visualshadernode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A comparison function for common types within the visual shader graph.



## Description


Compares `a` and `b` of `type` by `function`. Returns a boolean scalar. Translates to `if` instruction in shader code.



## Properties




```text
+--------------------------------------------------------------------+--------------------------------------------------------------------+-------+
| :ref:`Condition<enum_VisualShaderNodeCompare_Condition>`           | :ref:`condition<class_VisualShaderNodeCompare_property_condition>` | ``0`` |
+--------------------------------------------------------------------+--------------------------------------------------------------------+-------+
| :ref:`Function<enum_VisualShaderNodeCompare_Function>`             | :ref:`function<class_VisualShaderNodeCompare_property_function>`   | ``0`` |
+--------------------------------------------------------------------+--------------------------------------------------------------------+-------+
| :ref:`ComparisonType<enum_VisualShaderNodeCompare_ComparisonType>` | :ref:`type<class_VisualShaderNodeCompare_property_type>`           | ``0`` |
+--------------------------------------------------------------------+--------------------------------------------------------------------+-------+
```



----



## Enumerations




enum **ComparisonType**: `🔗`




A floating-point scalar.




An integer scalar.




An unsigned integer scalar.




A 2D vector type.




A 3D vector type.




A 4D vector type.




A boolean type.




A transform (`mat4`) type.




Represents the size of the `ComparisonType` enum.


----



enum **Function**: `🔗`




Comparison for equality (`a == b`).




Comparison for inequality (`a != b`).




Comparison for greater than (`a > b`). Cannot be used if `type` set to `CTYPE_BOOLEAN` or `CTYPE_TRANSFORM`.




Comparison for greater than or equal (`a >= b`). Cannot be used if `type` set to `CTYPE_BOOLEAN` or `CTYPE_TRANSFORM`.




Comparison for less than (`a < b`). Cannot be used if `type` set to `CTYPE_BOOLEAN` or `CTYPE_TRANSFORM`.




Comparison for less than or equal (`a <= b`). Cannot be used if `type` set to `CTYPE_BOOLEAN` or `CTYPE_TRANSFORM`.




Represents the size of the `Function` enum.


----



enum **Condition**: `🔗`




The result will be `true` if all components in the vector satisfy the comparison condition.




The result will be `true` if any component in the vector satisfies the comparison condition.




Represents the size of the `Condition` enum.


----



## Property Descriptions






- |void| **set_condition**\ (\ value\: `Condition`\ )
- `Condition` **get_condition**\ (\ )

Extra condition which is applied if `type` is set to `CTYPE_VECTOR_3D`.


----





- |void| **set_function**\ (\ value\: `Function`\ )
- `Function` **get_function**\ (\ )

A comparison function.


----





- |void| **set_comparison_type**\ (\ value\: `ComparisonType`\ )
- `ComparisonType` **get_comparison_type**\ (\ )

The type to be used in the comparison.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualShaderNode](class_visualshadernode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md)
