---
title: "Godot 4.7 - VisualShaderNodeParameter"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visualshadernodeparameter.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visualshadernodeparameter.rst) · [Unmodified local source](../../Source%20Files/classes/class_visualshadernodeparameter.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisualShaderNodeParameter


**Inherits:** [VisualShaderNode](class_visualshadernode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [VisualShaderNodeBooleanParameter](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodebooleanparameter.html), [VisualShaderNodeColorParameter](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodecolorparameter.html), [VisualShaderNodeFloatParameter](class_visualshadernodefloatparameter.md), [VisualShaderNodeIntParameter](class_visualshadernodeintparameter.md), [VisualShaderNodeTextureParameter](class_visualshadernodetextureparameter.md), [VisualShaderNodeTransformParameter](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodetransformparameter.html), [VisualShaderNodeUIntParameter](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeuintparameter.html), [VisualShaderNodeVec2Parameter](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodevec2parameter.html), [VisualShaderNodeVec3Parameter](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodevec3parameter.html), [VisualShaderNodeVec4Parameter](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodevec4parameter.html)

A base type for the parameters within the visual shader graph.



## Description


A parameter represents a variable in the shader which is set externally, i.e. from the [ShaderMaterial](class_shadermaterial.md). Parameters are exposed as properties in the [ShaderMaterial](class_shadermaterial.md) and can be assigned from the Inspector or from a script.



## Properties




```text
+------------------------------------------------------------+--------------------------------------------------------------------------------+--------+
| :ref:`int<class_int>`                                      | :ref:`instance_index<class_VisualShaderNodeParameter_property_instance_index>` | ``0``  |
+------------------------------------------------------------+--------------------------------------------------------------------------------+--------+
| :ref:`String<class_String>`                                | :ref:`parameter_name<class_VisualShaderNodeParameter_property_parameter_name>` | ``""`` |
+------------------------------------------------------------+--------------------------------------------------------------------------------+--------+
| :ref:`Qualifier<enum_VisualShaderNodeParameter_Qualifier>` | :ref:`qualifier<class_VisualShaderNodeParameter_property_qualifier>`           | ``0``  |
+------------------------------------------------------------+--------------------------------------------------------------------------------+--------+
```



----



## Enumerations




enum **Qualifier**: `🔗`




The parameter will be tied to the [ShaderMaterial](class_shadermaterial.md) using this shader.




The parameter will use a global value, defined in Project Settings.




The parameter will be tied to the node with attached [ShaderMaterial](class_shadermaterial.md) using this shader.




The parameter will be tied to the node with attached [ShaderMaterial](class_shadermaterial.md) using this shader. Enables setting a `instance_index` property.




Represents the size of the `Qualifier` enum.


----



## Property Descriptions






- |void| **set_instance_index**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_instance_index**\ (\ )

The index within 0-15 range, which is used to avoid clashes when shader used on multiple materials.


----





- |void| **set_parameter_name**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_parameter_name**\ (\ )

Name of the parameter, by which it can be accessed through the [ShaderMaterial](class_shadermaterial.md) properties.


----





- |void| **set_qualifier**\ (\ value\: `Qualifier`\ )
- `Qualifier` **get_qualifier**\ (\ )

Defines the scope of the parameter.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualShaderNode](class_visualshadernode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [VisualShaderNodeFloatParameter](class_visualshadernodefloatparameter.md) · [VisualShaderNodeIntParameter](class_visualshadernodeintparameter.md) · [VisualShaderNodeTextureParameter](class_visualshadernodetextureparameter.md) · [ShaderMaterial](class_shadermaterial.md) · [int](class_int.md) · [String](class_string.md)
