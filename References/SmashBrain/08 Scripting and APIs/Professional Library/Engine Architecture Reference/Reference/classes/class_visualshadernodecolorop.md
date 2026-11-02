---
title: "Godot 4.7 - VisualShaderNodeColorOp"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visualshadernodecolorop.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visualshadernodecolorop.rst) · [Unmodified local source](../../Source%20Files/classes/class_visualshadernodecolorop.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisualShaderNodeColorOp


**Inherits:** [VisualShaderNode](class_visualshadernode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A [Color](class_color.md) operator to be used within the visual shader graph.



## Description


Applies `operator` to two color inputs.



## Properties




```text
+--------------------------------------------------------+------------------------------------------------------------------+-------+
| :ref:`Operator<enum_VisualShaderNodeColorOp_Operator>` | :ref:`operator<class_VisualShaderNodeColorOp_property_operator>` | ``0`` |
+--------------------------------------------------------+------------------------------------------------------------------+-------+
```



----



## Enumerations




enum **Operator**: `🔗`




Produce a screen effect with the following formula:


```text
result = vec3(1.0) - (vec3(1.0) - a) * (vec3(1.0) - b);
```




Produce a difference effect with the following formula:


```text
result = abs(a - b);
```




Produce a darken effect with the following formula:


```text
result = min(a, b);
```




Produce a lighten effect with the following formula:


```text
result = max(a, b);
```




Produce an overlay effect with the following formula:


```text
for (int i = 0; i < 3; i++) {
    float base = a[i];
    float blend = b[i];
    if (base < 0.5) {
        result[i] = 2.0 * base * blend;
    } else {
        result[i] = 1.0 - 2.0 * (1.0 - blend) * (1.0 - base);
    }
}
```




Produce a dodge effect with the following formula:


```text
result = a / (vec3(1.0) - b);
```




Produce a burn effect with the following formula:


```text
result = vec3(1.0) - (vec3(1.0) - a) / b;
```




Produce a soft light effect with the following formula:


```text
for (int i = 0; i < 3; i++) {
    float base = a[i];
    float blend = b[i];
    if (base < 0.5) {
        result[i] = base * (blend + 0.5);
    } else {
        result[i] = 1.0 - (1.0 - base) * (1.0 - (blend - 0.5));
    }
}
```




Produce a hard light effect with the following formula:


```text
for (int i = 0; i < 3; i++) {
    float base = a[i];
    float blend = b[i];
    if (base < 0.5) {
        result[i] = base * (2.0 * blend);
    } else {
        result[i] = 1.0 - (1.0 - base) * (1.0 - 2.0 * (blend - 0.5));
    }
}
```




Represents the size of the `Operator` enum.


----



## Property Descriptions






- |void| **set_operator**\ (\ value\: `Operator`\ )
- `Operator` **get_operator**\ (\ )

An operator to be applied to the inputs.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualShaderNode](class_visualshadernode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Color](class_color.md)
