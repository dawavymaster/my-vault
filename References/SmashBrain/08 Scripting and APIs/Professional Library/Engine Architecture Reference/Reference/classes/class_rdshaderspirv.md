---
title: "Godot 4.7 - RDShaderSPIRV"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_rdshaderspirv.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_rdshaderspirv.rst) · [Unmodified local source](../../Source%20Files/classes/class_rdshaderspirv.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# RDShaderSPIRV


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

SPIR-V intermediate representation as part of an [RDShaderFile](https://docs.godotengine.org/en/4.7/classes/class_rdshaderfile.html) (used by [RenderingDevice](class_renderingdevice.md)).



## Description


**RDShaderSPIRV** represents an [RDShaderFile](https://docs.godotengine.org/en/4.7/classes/class_rdshaderfile.html)'s [SPIR-V](https://www.khronos.org/spir/) code for various shader stages, as well as possible compilation error messages. SPIR-V is a low-level intermediate shader representation. This intermediate representation is not used directly by GPUs for rendering, but it can be compiled into binary shaders that GPUs can understand. Unlike compiled shaders, SPIR-V is portable across GPU models and driver versions.

This object is used by [RenderingDevice](class_renderingdevice.md).



## Properties




```text
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`PackedByteArray<class_PackedByteArray>` | :ref:`bytecode_any_hit<class_RDShaderSPIRV_property_bytecode_any_hit>`                                         | ``PackedByteArray()`` |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`PackedByteArray<class_PackedByteArray>` | :ref:`bytecode_closest_hit<class_RDShaderSPIRV_property_bytecode_closest_hit>`                                 | ``PackedByteArray()`` |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`PackedByteArray<class_PackedByteArray>` | :ref:`bytecode_compute<class_RDShaderSPIRV_property_bytecode_compute>`                                         | ``PackedByteArray()`` |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`PackedByteArray<class_PackedByteArray>` | :ref:`bytecode_fragment<class_RDShaderSPIRV_property_bytecode_fragment>`                                       | ``PackedByteArray()`` |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`PackedByteArray<class_PackedByteArray>` | :ref:`bytecode_intersection<class_RDShaderSPIRV_property_bytecode_intersection>`                               | ``PackedByteArray()`` |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`PackedByteArray<class_PackedByteArray>` | :ref:`bytecode_miss<class_RDShaderSPIRV_property_bytecode_miss>`                                               | ``PackedByteArray()`` |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`PackedByteArray<class_PackedByteArray>` | :ref:`bytecode_raygen<class_RDShaderSPIRV_property_bytecode_raygen>`                                           | ``PackedByteArray()`` |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`PackedByteArray<class_PackedByteArray>` | :ref:`bytecode_tesselation_control<class_RDShaderSPIRV_property_bytecode_tesselation_control>`                 | ``PackedByteArray()`` |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`PackedByteArray<class_PackedByteArray>` | :ref:`bytecode_tesselation_evaluation<class_RDShaderSPIRV_property_bytecode_tesselation_evaluation>`           | ``PackedByteArray()`` |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`PackedByteArray<class_PackedByteArray>` | :ref:`bytecode_vertex<class_RDShaderSPIRV_property_bytecode_vertex>`                                           | ``PackedByteArray()`` |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`String<class_String>`                   | :ref:`compile_error_any_hit<class_RDShaderSPIRV_property_compile_error_any_hit>`                               | ``""``                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`String<class_String>`                   | :ref:`compile_error_closest_hit<class_RDShaderSPIRV_property_compile_error_closest_hit>`                       | ``""``                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`String<class_String>`                   | :ref:`compile_error_compute<class_RDShaderSPIRV_property_compile_error_compute>`                               | ``""``                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`String<class_String>`                   | :ref:`compile_error_fragment<class_RDShaderSPIRV_property_compile_error_fragment>`                             | ``""``                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`String<class_String>`                   | :ref:`compile_error_intersection<class_RDShaderSPIRV_property_compile_error_intersection>`                     | ``""``                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`String<class_String>`                   | :ref:`compile_error_miss<class_RDShaderSPIRV_property_compile_error_miss>`                                     | ``""``                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`String<class_String>`                   | :ref:`compile_error_raygen<class_RDShaderSPIRV_property_compile_error_raygen>`                                 | ``""``                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`String<class_String>`                   | :ref:`compile_error_tesselation_control<class_RDShaderSPIRV_property_compile_error_tesselation_control>`       | ``""``                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`String<class_String>`                   | :ref:`compile_error_tesselation_evaluation<class_RDShaderSPIRV_property_compile_error_tesselation_evaluation>` | ``""``                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------+-----------------------+
| :ref:`String<class_String>`                   | :ref:`compile_error_vertex<class_RDShaderSPIRV_property_compile_error_vertex>`                                 | ``""``                |
+-----------------------------------------------+----------------------------------------------------------------------------------------------------------------+-----------------------+
```




## Methods




```text
+-----------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedByteArray<class_PackedByteArray>` | :ref:`get_stage_bytecode<class_RDShaderSPIRV_method_get_stage_bytecode>`\ (\ stage\: :ref:`ShaderStage<enum_RenderingDevice_ShaderStage>`\ ) |const|                                                   |
+-----------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`                   | :ref:`get_stage_compile_error<class_RDShaderSPIRV_method_get_stage_compile_error>`\ (\ stage\: :ref:`ShaderStage<enum_RenderingDevice_ShaderStage>`\ ) |const|                                         |
+-----------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                        | :ref:`set_stage_bytecode<class_RDShaderSPIRV_method_set_stage_bytecode>`\ (\ stage\: :ref:`ShaderStage<enum_RenderingDevice_ShaderStage>`, bytecode\: :ref:`PackedByteArray<class_PackedByteArray>`\ ) |
+-----------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                        | :ref:`set_stage_compile_error<class_RDShaderSPIRV_method_set_stage_compile_error>`\ (\ stage\: :ref:`ShaderStage<enum_RenderingDevice_ShaderStage>`, compile_error\: :ref:`String<class_String>`\ )    |
+-----------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_stage_bytecode**\ (\ stage\: [ShaderStage](class_renderingdevice.md), bytecode\: [PackedByteArray](class_packedbytearray.md)\ )
- [PackedByteArray](class_packedbytearray.md) **get_stage_bytecode**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

The SPIR-V bytecode for the any hit shader stage.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedByteArray](class_packedbytearray.md) for more details.


----





- |void| **set_stage_bytecode**\ (\ stage\: [ShaderStage](class_renderingdevice.md), bytecode\: [PackedByteArray](class_packedbytearray.md)\ )
- [PackedByteArray](class_packedbytearray.md) **get_stage_bytecode**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

The SPIR-V bytecode for the closest hit shader stage.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedByteArray](class_packedbytearray.md) for more details.


----





- |void| **set_stage_bytecode**\ (\ stage\: [ShaderStage](class_renderingdevice.md), bytecode\: [PackedByteArray](class_packedbytearray.md)\ )
- [PackedByteArray](class_packedbytearray.md) **get_stage_bytecode**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

The SPIR-V bytecode for the compute shader stage.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedByteArray](class_packedbytearray.md) for more details.


----





- |void| **set_stage_bytecode**\ (\ stage\: [ShaderStage](class_renderingdevice.md), bytecode\: [PackedByteArray](class_packedbytearray.md)\ )
- [PackedByteArray](class_packedbytearray.md) **get_stage_bytecode**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

The SPIR-V bytecode for the fragment shader stage.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedByteArray](class_packedbytearray.md) for more details.


----





- |void| **set_stage_bytecode**\ (\ stage\: [ShaderStage](class_renderingdevice.md), bytecode\: [PackedByteArray](class_packedbytearray.md)\ )
- [PackedByteArray](class_packedbytearray.md) **get_stage_bytecode**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

The SPIR-V bytecode for the intersection shader stage.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedByteArray](class_packedbytearray.md) for more details.


----





- |void| **set_stage_bytecode**\ (\ stage\: [ShaderStage](class_renderingdevice.md), bytecode\: [PackedByteArray](class_packedbytearray.md)\ )
- [PackedByteArray](class_packedbytearray.md) **get_stage_bytecode**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

The SPIR-V bytecode for the miss shader stage.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedByteArray](class_packedbytearray.md) for more details.


----





- |void| **set_stage_bytecode**\ (\ stage\: [ShaderStage](class_renderingdevice.md), bytecode\: [PackedByteArray](class_packedbytearray.md)\ )
- [PackedByteArray](class_packedbytearray.md) **get_stage_bytecode**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

The SPIR-V bytecode for the ray generation shader stage.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedByteArray](class_packedbytearray.md) for more details.


----





- |void| **set_stage_bytecode**\ (\ stage\: [ShaderStage](class_renderingdevice.md), bytecode\: [PackedByteArray](class_packedbytearray.md)\ )
- [PackedByteArray](class_packedbytearray.md) **get_stage_bytecode**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

The SPIR-V bytecode for the tessellation control shader stage.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedByteArray](class_packedbytearray.md) for more details.


----





- |void| **set_stage_bytecode**\ (\ stage\: [ShaderStage](class_renderingdevice.md), bytecode\: [PackedByteArray](class_packedbytearray.md)\ )
- [PackedByteArray](class_packedbytearray.md) **get_stage_bytecode**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

The SPIR-V bytecode for the tessellation evaluation shader stage.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedByteArray](class_packedbytearray.md) for more details.


----





- |void| **set_stage_bytecode**\ (\ stage\: [ShaderStage](class_renderingdevice.md), bytecode\: [PackedByteArray](class_packedbytearray.md)\ )
- [PackedByteArray](class_packedbytearray.md) **get_stage_bytecode**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

The SPIR-V bytecode for the vertex shader stage.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedByteArray](class_packedbytearray.md) for more details.


----





- |void| **set_stage_compile_error**\ (\ stage\: [ShaderStage](class_renderingdevice.md), compile_error\: [String](class_string.md)\ )
- [String](class_string.md) **get_stage_compile_error**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

The compilation error message for the any hit shader stage (set by the SPIR-V compiler and Godot). If empty, shader compilation was successful.


----





- |void| **set_stage_compile_error**\ (\ stage\: [ShaderStage](class_renderingdevice.md), compile_error\: [String](class_string.md)\ )
- [String](class_string.md) **get_stage_compile_error**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

The compilation error message for the closest hit shader stage (set by the SPIR-V compiler and Godot). If empty, shader compilation was successful.


----





- |void| **set_stage_compile_error**\ (\ stage\: [ShaderStage](class_renderingdevice.md), compile_error\: [String](class_string.md)\ )
- [String](class_string.md) **get_stage_compile_error**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

The compilation error message for the compute shader stage (set by the SPIR-V compiler and Godot). If empty, shader compilation was successful.


----





- |void| **set_stage_compile_error**\ (\ stage\: [ShaderStage](class_renderingdevice.md), compile_error\: [String](class_string.md)\ )
- [String](class_string.md) **get_stage_compile_error**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

The compilation error message for the fragment shader stage (set by the SPIR-V compiler and Godot). If empty, shader compilation was successful.


----





- |void| **set_stage_compile_error**\ (\ stage\: [ShaderStage](class_renderingdevice.md), compile_error\: [String](class_string.md)\ )
- [String](class_string.md) **get_stage_compile_error**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

The compilation error message for the intersection shader stage (set by the SPIR-V compiler and Godot). If empty, shader compilation was successful.


----





- |void| **set_stage_compile_error**\ (\ stage\: [ShaderStage](class_renderingdevice.md), compile_error\: [String](class_string.md)\ )
- [String](class_string.md) **get_stage_compile_error**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

The compilation error message for the miss shader stage (set by the SPIR-V compiler and Godot). If empty, shader compilation was successful.


----





- |void| **set_stage_compile_error**\ (\ stage\: [ShaderStage](class_renderingdevice.md), compile_error\: [String](class_string.md)\ )
- [String](class_string.md) **get_stage_compile_error**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

The compilation error message for the ray generation shader stage (set by the SPIR-V compiler and Godot). If empty, shader compilation was successful.


----





- |void| **set_stage_compile_error**\ (\ stage\: [ShaderStage](class_renderingdevice.md), compile_error\: [String](class_string.md)\ )
- [String](class_string.md) **get_stage_compile_error**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

The compilation error message for the tessellation control shader stage (set by the SPIR-V compiler and Godot). If empty, shader compilation was successful.


----





- |void| **set_stage_compile_error**\ (\ stage\: [ShaderStage](class_renderingdevice.md), compile_error\: [String](class_string.md)\ )
- [String](class_string.md) **get_stage_compile_error**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

The compilation error message for the tessellation evaluation shader stage (set by the SPIR-V compiler and Godot). If empty, shader compilation was successful.


----





- |void| **set_stage_compile_error**\ (\ stage\: [ShaderStage](class_renderingdevice.md), compile_error\: [String](class_string.md)\ )
- [String](class_string.md) **get_stage_compile_error**\ (\ stage\: [ShaderStage](class_renderingdevice.md)\ ) |const|

The compilation error message for the vertex shader stage (set by the SPIR-V compiler and Godot). If empty, shader compilation was successful.


----



## Method Descriptions





Equivalent to getting one of `bytecode_compute`, `bytecode_fragment`, `bytecode_tesselation_control`, `bytecode_tesselation_evaluation`, `bytecode_vertex`.


----




Returns the compilation error message for the given shader `stage`. Equivalent to getting one of `compile_error_compute`, `compile_error_fragment`, `compile_error_tesselation_control`, `compile_error_tesselation_evaluation`, `compile_error_vertex`.


----



|void| **set_stage_bytecode**\ (\ stage\: [ShaderStage](class_renderingdevice.md), bytecode\: [PackedByteArray](class_packedbytearray.md)\ ) `🔗`

Sets the SPIR-V `bytecode` for the given shader `stage`. Equivalent to setting one of `bytecode_compute`, `bytecode_fragment`, `bytecode_tesselation_control`, `bytecode_tesselation_evaluation`, `bytecode_vertex`.


----



|void| **set_stage_compile_error**\ (\ stage\: [ShaderStage](class_renderingdevice.md), compile_error\: [String](class_string.md)\ ) `🔗`

Sets the compilation error message for the given shader `stage` to `compile_error`. Equivalent to setting one of `compile_error_compute`, `compile_error_fragment`, `compile_error_tesselation_control`, `compile_error_tesselation_evaluation`, `compile_error_vertex`.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [RenderingDevice](class_renderingdevice.md) · [PackedByteArray](class_packedbytearray.md) · [String](class_string.md)
