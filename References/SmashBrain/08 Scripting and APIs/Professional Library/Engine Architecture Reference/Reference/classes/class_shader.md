---
title: "Godot 4.7 - Shader"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_shader.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_shader.rst) · [Unmodified local source](../../Source%20Files/classes/class_shader.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Shader


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [VisualShader](class_visualshader.md)

A shader implemented in the Godot shading language.



## Description


A custom shader program implemented in the Godot shading language, saved with the `.gdshader` extension.

This class is used by a [ShaderMaterial](class_shadermaterial.md) and allows you to write your own custom behavior for rendering visual items or updating particle information. For a detailed explanation and usage, please see the tutorials linked below.



## Tutorials


- [Shaders documentation index](https://docs.godotengine.org/en/4.7/tutorials/shaders/index.html)



## Properties




```text
+-----------------------------+-----------------------------------------+--------+
| :ref:`String<class_String>` | :ref:`code<class_Shader_property_code>` | ``""`` |
+-----------------------------+-----------------------------------------+--------+
```




## Methods




```text
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Texture<class_Texture>` | :ref:`get_default_texture_parameter<class_Shader_method_get_default_texture_parameter>`\ (\ name\: :ref:`StringName<class_StringName>`, index\: :ref:`int<class_int>` = 0\ ) |const|                                  |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Mode<enum_Shader_Mode>` | :ref:`get_mode<class_Shader_method_get_mode>`\ (\ ) |const|                                                                                                                                                           |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`     | :ref:`get_shader_uniform_list<class_Shader_method_get_shader_uniform_list>`\ (\ get_groups\: :ref:`bool<class_bool>` = false\ )                                                                                       |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`inspect_native_shader_code<class_Shader_method_inspect_native_shader_code>`\ (\ )                                                                                                                               |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_default_texture_parameter<class_Shader_method_set_default_texture_parameter>`\ (\ name\: :ref:`StringName<class_StringName>`, texture\: :ref:`Texture<class_Texture>`, index\: :ref:`int<class_int>` = 0\ ) |
+-------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **Mode**: `🔗`




Mode used to draw all 3D objects.




Mode used to draw all 2D objects.




Mode used to calculate particle information on a per-particle basis. Not used for drawing.




Mode used for drawing skies. Only works with shaders attached to [Sky](class_sky.md) objects.




Mode used for setting the color and density of volumetric fog effect.




Mode used for drawing to DrawableTexture resources via blit calls.


----



## Property Descriptions






- |void| **set_code**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_code**\ (\ )

Returns the shader's code as the user has written it, not the full generated code used internally.


----



## Method Descriptions





Returns the texture that is set as default for the specified parameter.

**Note:** `name` must match the name of the uniform in the code exactly.

**Note:** If the sampler array is used use `index` to access the specified texture.


----




Returns the shader mode for the shader.


----




Returns the list of shader uniforms that can be assigned to a [ShaderMaterial](class_shadermaterial.md), for use with [ShaderMaterial.set_shader_parameter()](class_shadermaterial.md) and [ShaderMaterial.get_shader_parameter()](class_shadermaterial.md). The parameters returned are contained in dictionaries in a similar format to the ones returned by [Object.get_property_list()](class_object.md).

If argument `get_groups` is `true`, parameter grouping hints are also included in the list.


----



|void| **inspect_native_shader_code**\ (\ ) `🔗`

Only available when running in the editor. Opens a popup that visualizes the generated shader code, including all variants and internal shader code. See also [Material.inspect_native_shader_code()](class_material.md).


----



|void| **set_default_texture_parameter**\ (\ name\: [StringName](class_stringname.md), texture\: [Texture](https://docs.godotengine.org/en/4.7/classes/class_texture.html), index\: [int](class_int.md) = 0\ ) `🔗`

Sets the default texture to be used with a texture uniform. The default is used if a texture is not set in the [ShaderMaterial](class_shadermaterial.md).

**Note:** `name` must match the name of the uniform in the code exactly.

**Note:** If the sampler array is used use `index` to access the specified texture.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [VisualShader](class_visualshader.md) · [ShaderMaterial](class_shadermaterial.md) · [String](class_string.md) · [StringName](class_stringname.md) · [int](class_int.md) · [Array](class_array.md) · [bool](class_bool.md) · [Sky](class_sky.md) · [Material](class_material.md)
