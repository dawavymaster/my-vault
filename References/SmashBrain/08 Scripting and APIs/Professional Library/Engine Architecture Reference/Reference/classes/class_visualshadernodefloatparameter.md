---
title: "Godot 4.7 - VisualShaderNodeFloatParameter"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visualshadernodefloatparameter.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visualshadernodefloatparameter.rst) · [Unmodified local source](../../Source%20Files/classes/class_visualshadernodefloatparameter.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisualShaderNodeFloatParameter


**Inherits:** [VisualShaderNodeParameter](class_visualshadernodeparameter.md) **<** [VisualShaderNode](class_visualshadernode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A scalar float parameter to be used within the visual shader graph.



## Description


Translated to `uniform float` in the shader language.



## Properties




```text
+-------------------------------------------------------+---------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                             | :ref:`default_value<class_VisualShaderNodeFloatParameter_property_default_value>`                 | ``0.0``   |
+-------------------------------------------------------+---------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                               | :ref:`default_value_enabled<class_VisualShaderNodeFloatParameter_property_default_value_enabled>` | ``false`` |
+-------------------------------------------------------+---------------------------------------------------------------------------------------------------+-----------+
| :ref:`Hint<enum_VisualShaderNodeFloatParameter_Hint>` | :ref:`hint<class_VisualShaderNodeFloatParameter_property_hint>`                                   | ``0``     |
+-------------------------------------------------------+---------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                             | :ref:`max<class_VisualShaderNodeFloatParameter_property_max>`                                     | ``1.0``   |
+-------------------------------------------------------+---------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                             | :ref:`min<class_VisualShaderNodeFloatParameter_property_min>`                                     | ``0.0``   |
+-------------------------------------------------------+---------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                             | :ref:`step<class_VisualShaderNodeFloatParameter_property_step>`                                   | ``0.1``   |
+-------------------------------------------------------+---------------------------------------------------------------------------------------------------+-----------+
```



----



## Enumerations




enum **Hint**: `🔗`




No hint used.




A range hint for scalar value, which limits possible input values between `min` and `max`. Translated to `hint_range(min, max)` in shader code.




A range hint for scalar value with step, which limits possible input values between `min` and `max`, with a step (increment) of `step`). Translated to `hint_range(min, max, step)` in shader code.




Represents the size of the `Hint` enum.


----



## Property Descriptions






- |void| **set_default_value**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_default_value**\ (\ )

A default value to be assigned within the shader.


----





- |void| **set_default_value_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_default_value_enabled**\ (\ )

Enables usage of the `default_value`.


----





- |void| **set_hint**\ (\ value\: `Hint`\ )
- `Hint` **get_hint**\ (\ )

A hint applied to the uniform, which controls the values it can take when set through the Inspector.


----





- |void| **set_max**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_max**\ (\ )

Minimum value for range hints. Used if `hint` is set to `HINT_RANGE` or `HINT_RANGE_STEP`.


----





- |void| **set_min**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_min**\ (\ )

Maximum value for range hints. Used if `hint` is set to `HINT_RANGE` or `HINT_RANGE_STEP`.


----





- |void| **set_step**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_step**\ (\ )

Step (increment) value for the range hint with step. Used if `hint` is set to `HINT_RANGE_STEP`.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualShaderNodeParameter](class_visualshadernodeparameter.md) · [VisualShaderNode](class_visualshadernode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [float](class_float.md) · [bool](class_bool.md)
