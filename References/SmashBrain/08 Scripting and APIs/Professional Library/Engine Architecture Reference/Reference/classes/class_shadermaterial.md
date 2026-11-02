---
title: "Godot 4.7 - ShaderMaterial"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_shadermaterial.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_shadermaterial.rst) · [Unmodified local source](../../Source%20Files/classes/class_shadermaterial.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ShaderMaterial


**Inherits:** [Material](class_material.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A material defined by a custom [Shader](class_shader.md) program and the values of its shader parameters.



## Description


A material that uses a custom [Shader](class_shader.md) program to render visual items (canvas items, meshes, skies, fog), or to process particles. Compared to other materials, **ShaderMaterial** gives deeper control over the generated shader code. For more information, see the shaders documentation index below.

Multiple **ShaderMaterial**\ s can use the same shader and configure different values for the shader uniforms.

**Note:** For performance reasons, the [Resource.changed](class_resource.md) signal is only emitted when the [Resource.resource_name](class_resource.md) changes. Only in editor, it is also emitted for `shader` changes.



## Tutorials


- [Shaders documentation index](https://docs.godotengine.org/en/4.7/tutorials/shaders/index.html)



## Properties




```text
+-----------------------------+-----------------------------------------------------+
| :ref:`Shader<class_Shader>` | :ref:`shader<class_ShaderMaterial_property_shader>` |
+-----------------------------+-----------------------------------------------------+
```




## Methods




```text
+-------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>` | :ref:`get_shader_parameter<class_ShaderMaterial_method_get_shader_parameter>`\ (\ param\: :ref:`StringName<class_StringName>`\ ) |const|                                |
+-------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_shader_parameter<class_ShaderMaterial_method_set_shader_parameter>`\ (\ param\: :ref:`StringName<class_StringName>`, value\: :ref:`Variant<class_Variant>`\ ) |
+-------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_shader**\ (\ value\: [Shader](class_shader.md)\ )
- [Shader](class_shader.md) **get_shader**\ (\ )

The [Shader](class_shader.md) program used to render this material.


----



## Method Descriptions





Returns the current value set for this material of a uniform in the shader.


----



|void| **set_shader_parameter**\ (\ param\: [StringName](class_stringname.md), value\: [Variant](class_variant.md)\ ) `🔗`

Changes the value set for this material of a uniform in the shader.

**Note:** `param` is case-sensitive and must match the name of the uniform in the code exactly (not the capitalized name in the inspector).

**Note:** Changes to the shader uniform will be effective on all instances using this **ShaderMaterial**. To prevent this, use per-instance uniforms with [CanvasItem.set_instance_shader_parameter()](class_canvasitem.md), [GeometryInstance3D.set_instance_shader_parameter()](class_geometryinstance3d.md) or duplicate the **ShaderMaterial** resource using [Resource.duplicate()](class_resource.md). Per-instance uniforms allow for better shader reuse and are therefore faster, so they should be preferred over duplicating the **ShaderMaterial** when possible.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Material](class_material.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Shader](class_shader.md) · [Variant](class_variant.md) · [StringName](class_stringname.md) · [CanvasItem](class_canvasitem.md) · [GeometryInstance3D](class_geometryinstance3d.md)
