---
title: "Godot 4.7 - VisualShaderNodeColorFunc"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visualshadernodecolorfunc.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visualshadernodecolorfunc.rst) · [Unmodified local source](../../Source%20Files/classes/class_visualshadernodecolorfunc.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisualShaderNodeColorFunc


**Inherits:** [VisualShaderNode](class_visualshadernode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A [Color](class_color.md) function to be used within the visual shader graph.



## Description


Accept a [Color](class_color.md) to the input port and transform it according to `function`.



## Properties




```text
+----------------------------------------------------------+--------------------------------------------------------------------+-------+
| :ref:`Function<enum_VisualShaderNodeColorFunc_Function>` | :ref:`function<class_VisualShaderNodeColorFunc_property_function>` | ``0`` |
+----------------------------------------------------------+--------------------------------------------------------------------+-------+
```



----



## Enumerations




enum **Function**: `🔗`




Converts the color to grayscale using the following formula:


```text
vec3 c = input;
float max1 = max(c.r, c.g);
float max2 = max(max1, c.b);
float max3 = max(max1, max2);
return vec3(max3, max3, max3);
```




Converts HSV vector to RGB equivalent.




Converts RGB vector to HSV equivalent.




Applies sepia tone effect using the following formula:


```text
vec3 c = input;
float r = (c.r * 0.393) + (c.g * 0.769) + (c.b * 0.189);
float g = (c.r * 0.349) + (c.g * 0.686) + (c.b * 0.168);
float b = (c.r * 0.272) + (c.g * 0.534) + (c.b * 0.131);
return vec3(r, g, b);
```




Converts color from linear encoding to nonlinear sRGB encoding using the following formula:


```text
const vec3 a = vec3(0.055f);
return mix((vec3(1.0f) + a) * pow(c.rgb, vec3(1.0f / 2.4f)) - a, 12.92f * c.rgb, lessThan(c.rgb, vec3(0.0031308f)));
```

The Compatibility renderer uses a simpler formula that may produce undefined behavior with negative input values:


```text
vec3 c = input;
return max(vec3(1.055) * pow(c, vec3(0.416666667)) - vec3(0.055), vec3(0.0));
```




Converts color from nonlinear sRGB encoding to linear encoding using the following formula:


```text
vec3 c = input;
return mix(pow((c.rgb + vec3(0.055)) * (1.0 / (1.0 + 0.055)), vec3(2.4)), c.rgb * (1.0 / 12.92), lessThan(c.rgb, vec3(0.04045)));
```

The Compatibility renderer uses a simpler formula that behaves poorly with negative input values:


```text
vec3 c = input;
return c * (c * (c * 0.305306011 + 0.682171111) + 0.012522878);
```




Represents the size of the `Function` enum.


----



## Property Descriptions






- |void| **set_function**\ (\ value\: `Function`\ )
- `Function` **get_function**\ (\ )

A function to be applied to the input color.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualShaderNode](class_visualshadernode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Color](class_color.md)
