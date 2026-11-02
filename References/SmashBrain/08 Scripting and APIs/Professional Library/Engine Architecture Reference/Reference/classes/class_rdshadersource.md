---
title: "Godot 4.7 - RDShaderSource"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_rdshadersource.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_rdshadersource.rst) · [Unmodified local source](../../Source%20Files/classes/class_rdshadersource.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# RDShaderSource


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Shader source code (used by [RenderingDevice](class_renderingdevice.md)).



## Description


Shader source code in text form.

See also [RDShaderFile](https://docs.godotengine.org/en/4.7/classes/class_rdshaderfile.html). **RDShaderSource** is only meant to be used with the [RenderingDevice](class_renderingdevice.md) API. It should not be confused with Godot's own [Shader](class_shader.md) resource, which is what Godot's various nodes use for high-level shader programming.



## Properties




```text
+------------------------------------------------------------+---------------------------------------------------------------------------------------------------+--------+
| :ref:`ShaderLanguage<enum_RenderingDevice_ShaderLanguage>` | :ref:`language<class_RDShaderSource_property_language>`                                           | ``0``  |
+------------------------------------------------------------+---------------------------------------------------------------------------------------------------+--------+
| :ref:`String<class_String>`                                | :ref:`source_any_hit<class_RDShaderSource_property_source_any_hit>`                               | ``""`` |
+------------------------------------------------------------+---------------------------------------------------------------------------------------------------+--------+
| :ref:`String<class_String>`                                | :ref:`source_closest_hit<class_RDShaderSource_property_source_closest_hit>`                       | ``""`` |
+------------------------------------------------------------+---------------------------------------------------------------------------------------------------+--------+
| :ref:`String<class_String>`                                | :ref:`source_compute<class_RDShaderSource_property_source_compute>`                               | ``""`` |
+------------------------------------------------------------+---------------------------------------------------------------------------------------------------+--------+
| :ref:`String<class_String>`                                | :ref:`source_fragment<class_RDShaderSource_property_source_fragment>`                             | ``""`` |
+------------------------------------------------------------+---------------------------------------------------------------------------------------------------+--------+
| :ref:`String<class_String>`                                | :ref:`source_intersection<class_RDShaderSource_property_source_intersection>`                     | ``""`` |
+------------------------------------------------------------+---------------------------------------------------------------------------------------------------+--------+
| :ref:`String<class_String>`                                | :ref:`source_miss<class_RDShaderSource_property_source_miss>`                                     | ``""`` |
+------------------------------------------------------------+---------------------------------------------------------------------------------------------------+--------+
| :ref:`String<class_String>`                                | :ref:`source_raygen<class_RDShaderSource_property_source_raygen>`                                 | ``""`` |
+------------------------------------------------------------+---------------------------------------------------------------------------------------------------+--------+
| :ref:`String<class_String>`                                | :ref:`source_tesselation_control<class_RDShaderSource_property_source_tesselation_control>`       | ``""`` |
+------------------------------------------------------------+---------------------------------------------------------------------------------------------------+--------+
| :ref:`String<class_String>`                                | :ref:`source_tesselation_evaluation<class_RDShaderSource_property_source_tesselation_evaluation>` | ``""`` |
+------------------------------------------------------------+---------------------------------------------------------------------------------------------------+--------+
| :ref:`String<class_String>`                                | :ref:`source_vertex<class_RDShaderSource_property_source_vertex>`                                 | ``""`` |
+------------------------------------------------------------+---------------------------------------------------------------------------------------------------+--------+
```




## Methods




```text
+-----------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`get_stage_source<class_RDShaderSource_method_get_stage_source>`\ (\ stage\: :ref:`ShaderStage<enum_RenderingDevice_ShaderStage>`\ ) |const|                               |
+-----------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`set_stage_source<class_RDShaderSource_method_set_stage_source>`\ (\ stage\: :ref:`ShaderStage<enum_RenderingDevice_ShaderStage>`, source\: :ref:`String<class_String>`\ ) |
+-----------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_language**\ (\ value\: [ShaderLanguage](class_renderingdevice.md)\ )
- [ShaderLanguage](class_renderingdevice.md) **get_language**\ (\ )

The language the shader is written in.


----





- |void| **set_stage_source**\ (\ stage\: [ShaderStage](class_renderingdevice.md), source\: [String](class_string.md)\ )
- [String](class_string.md) **get_stage_source**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

Source code for the shader's any hit stage.


----





- |void| **set_stage_source**\ (\ stage\: [ShaderStage](class_renderingdevice.md), source\: [String](class_string.md)\ )
- [String](class_string.md) **get_stage_source**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

Source code for the shader's closest hit stage.


----





- |void| **set_stage_source**\ (\ stage\: [ShaderStage](class_renderingdevice.md), source\: [String](class_string.md)\ )
- [String](class_string.md) **get_stage_source**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

Source code for the shader's compute stage.


----





- |void| **set_stage_source**\ (\ stage\: [ShaderStage](class_renderingdevice.md), source\: [String](class_string.md)\ )
- [String](class_string.md) **get_stage_source**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

Source code for the shader's fragment stage.


----





- |void| **set_stage_source**\ (\ stage\: [ShaderStage](class_renderingdevice.md), source\: [String](class_string.md)\ )
- [String](class_string.md) **get_stage_source**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

Source code for the shader's intersection stage.


----





- |void| **set_stage_source**\ (\ stage\: [ShaderStage](class_renderingdevice.md), source\: [String](class_string.md)\ )
- [String](class_string.md) **get_stage_source**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

Source code for the shader's miss stage.


----





- |void| **set_stage_source**\ (\ stage\: [ShaderStage](class_renderingdevice.md), source\: [String](class_string.md)\ )
- [String](class_string.md) **get_stage_source**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

Source code for the shader's ray generation stage.


----





- |void| **set_stage_source**\ (\ stage\: [ShaderStage](class_renderingdevice.md), source\: [String](class_string.md)\ )
- [String](class_string.md) **get_stage_source**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

Source code for the shader's tessellation control stage.


----





- |void| **set_stage_source**\ (\ stage\: [ShaderStage](class_renderingdevice.md), source\: [String](class_string.md)\ )
- [String](class_string.md) **get_stage_source**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

Source code for the shader's tessellation evaluation stage.


----





- |void| **set_stage_source**\ (\ stage\: [ShaderStage](class_renderingdevice.md), source\: [String](class_string.md)\ )
- [String](class_string.md) **get_stage_source**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

Source code for the shader's vertex stage.


----



## Method Descriptions





Returns source code for the specified shader `stage`. Equivalent to getting one of `source_compute`, `source_fragment`, `source_tesselation_control`, `source_tesselation_evaluation` or `source_vertex`.


----



|void| **set_stage_source**\ (\ stage\: [ShaderStage](class_renderingdevice.md), source\: [String](class_string.md)\ ) `🔗`

Sets `source` code for the specified shader `stage`. Equivalent to setting one of `source_compute`, `source_fragment`, `source_tesselation_control`, `source_tesselation_evaluation` or `source_vertex`.

**Note:** If you set the compute shader source code using this method directly, remember to remove the Godot-specific hint `#[compute]`.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [RenderingDevice](class_renderingdevice.md) · [Shader](class_shader.md) · [String](class_string.md)
