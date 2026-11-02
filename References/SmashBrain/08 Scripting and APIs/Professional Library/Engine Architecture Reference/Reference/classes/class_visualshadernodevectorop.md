---
title: "Godot 4.7 - VisualShaderNodeVectorOp"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visualshadernodevectorop.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visualshadernodevectorop.rst) · [Unmodified local source](../../Source%20Files/classes/class_visualshadernodevectorop.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisualShaderNodeVectorOp


**Inherits:** [VisualShaderNodeVectorBase](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodevectorbase.html) **<** [VisualShaderNode](class_visualshadernode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A vector operator to be used within the visual shader graph.



## Description


A visual shader node for use of vector operators. Operates on vector `a` and vector `b`.



## Properties




```text
+---------------------------------------------------------+-------------------------------------------------------------------+-------+
| :ref:`Operator<enum_VisualShaderNodeVectorOp_Operator>` | :ref:`operator<class_VisualShaderNodeVectorOp_property_operator>` | ``0`` |
+---------------------------------------------------------+-------------------------------------------------------------------+-------+
```



----



## Enumerations




enum **Operator**: `🔗`




Adds two vectors.




Subtracts a vector from a vector.




Multiplies two vectors.




Divides vector by vector.




Returns the remainder of the two vectors.




Returns the value of the first parameter raised to the power of the second, for each component of the vectors.




Returns the greater of two values, for each component of the vectors.




Returns the lesser of two values, for each component of the vectors.




Calculates the cross product of two vectors.




Returns the arc-tangent of the parameters.




Returns the vector that points in the direction of reflection. `a` is incident vector and `b` is the normal vector.




Vector step operator. Returns `0.0` if `a` is smaller than `b` and `1.0` otherwise.




Represents the size of the `Operator` enum.


----



## Property Descriptions






- |void| **set_operator**\ (\ value\: `Operator`\ )
- `Operator` **get_operator**\ (\ )

The operator to be used.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualShaderNode](class_visualshadernode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md)
