---
title: "Godot 4.7 - VisualShader"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visualshader.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visualshader.rst) · [Unmodified local source](../../Source%20Files/classes/class_visualshader.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisualShader


**Inherits:** [Shader](class_shader.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A custom shader program with a visual editor.



## Description


This class provides a graph-like visual editor for creating a [Shader](class_shader.md). Although **VisualShader**\ s do not require coding, they share the same logic with script shaders. They use [VisualShaderNode](class_visualshadernode.md)\ s that can be connected to each other to control the flow of the shader. The visual shader graph is converted to a script shader behind the scenes.



## Tutorials


- [Using VisualShaders](../tutorials/shaders/visual_shaders.md)



## Properties




```text
+-------------------------------+---------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`graph_offset<class_VisualShader_property_graph_offset>` |
+-------------------------------+---------------------------------------------------------------+
```




## Methods




```text
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_node<class_VisualShader_method_add_node>`\ (\ type\: :ref:`Type<enum_VisualShader_Type>`, node\: :ref:`VisualShaderNode<class_VisualShaderNode>`, position\: :ref:`Vector2<class_Vector2>`, id\: :ref:`int<class_int>`\ )                                       |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`add_varying<class_VisualShader_method_add_varying>`\ (\ name\: :ref:`String<class_String>`, mode\: :ref:`VaryingMode<enum_VisualShader_VaryingMode>`, type\: :ref:`VaryingType<enum_VisualShader_VaryingType>`\ )                                                   |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`attach_node_to_frame<class_VisualShader_method_attach_node_to_frame>`\ (\ type\: :ref:`Type<enum_VisualShader_Type>`, id\: :ref:`int<class_int>`, frame\: :ref:`int<class_int>`\ )                                                                                  |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`can_connect_nodes<class_VisualShader_method_can_connect_nodes>`\ (\ type\: :ref:`Type<enum_VisualShader_Type>`, from_node\: :ref:`int<class_int>`, from_port\: :ref:`int<class_int>`, to_node\: :ref:`int<class_int>`, to_port\: :ref:`int<class_int>`\ ) |const|   |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`                            | :ref:`connect_nodes<class_VisualShader_method_connect_nodes>`\ (\ type\: :ref:`Type<enum_VisualShader_Type>`, from_node\: :ref:`int<class_int>`, from_port\: :ref:`int<class_int>`, to_node\: :ref:`int<class_int>`, to_port\: :ref:`int<class_int>`\ )                   |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`connect_nodes_forced<class_VisualShader_method_connect_nodes_forced>`\ (\ type\: :ref:`Type<enum_VisualShader_Type>`, from_node\: :ref:`int<class_int>`, from_port\: :ref:`int<class_int>`, to_node\: :ref:`int<class_int>`, to_port\: :ref:`int<class_int>`\ )     |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`detach_node_from_frame<class_VisualShader_method_detach_node_from_frame>`\ (\ type\: :ref:`Type<enum_VisualShader_Type>`, id\: :ref:`int<class_int>`\ )                                                                                                             |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`disconnect_nodes<class_VisualShader_method_disconnect_nodes>`\ (\ type\: :ref:`Type<enum_VisualShader_Type>`, from_node\: :ref:`int<class_int>`, from_port\: :ref:`int<class_int>`, to_node\: :ref:`int<class_int>`, to_port\: :ref:`int<class_int>`\ )             |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`VisualShaderNode<class_VisualShaderNode>`                  | :ref:`get_node<class_VisualShader_method_get_node>`\ (\ type\: :ref:`Type<enum_VisualShader_Type>`, id\: :ref:`int<class_int>`\ ) |const|                                                                                                                                 |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Dictionary<class_Dictionary>`\] | :ref:`get_node_connections<class_VisualShader_method_get_node_connections>`\ (\ type\: :ref:`Type<enum_VisualShader_Type>`\ ) |const|                                                                                                                                     |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedInt32Array<class_PackedInt32Array>`                  | :ref:`get_node_list<class_VisualShader_method_get_node_list>`\ (\ type\: :ref:`Type<enum_VisualShader_Type>`\ ) |const|                                                                                                                                                   |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`                                    | :ref:`get_node_position<class_VisualShader_method_get_node_position>`\ (\ type\: :ref:`Type<enum_VisualShader_Type>`, id\: :ref:`int<class_int>`\ ) |const|                                                                                                               |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                            | :ref:`get_valid_node_id<class_VisualShader_method_get_valid_node_id>`\ (\ type\: :ref:`Type<enum_VisualShader_Type>`\ ) |const|                                                                                                                                           |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`has_varying<class_VisualShader_method_has_varying>`\ (\ name\: :ref:`String<class_String>`\ ) |const|                                                                                                                                                               |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                          | :ref:`is_node_connection<class_VisualShader_method_is_node_connection>`\ (\ type\: :ref:`Type<enum_VisualShader_Type>`, from_node\: :ref:`int<class_int>`, from_port\: :ref:`int<class_int>`, to_node\: :ref:`int<class_int>`, to_port\: :ref:`int<class_int>`\ ) |const| |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`remove_node<class_VisualShader_method_remove_node>`\ (\ type\: :ref:`Type<enum_VisualShader_Type>`, id\: :ref:`int<class_int>`\ )                                                                                                                                   |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`remove_varying<class_VisualShader_method_remove_varying>`\ (\ name\: :ref:`String<class_String>`\ )                                                                                                                                                                 |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`replace_node<class_VisualShader_method_replace_node>`\ (\ type\: :ref:`Type<enum_VisualShader_Type>`, id\: :ref:`int<class_int>`, new_class\: :ref:`StringName<class_StringName>`\ )                                                                                |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`set_mode<class_VisualShader_method_set_mode>`\ (\ mode\: :ref:`Mode<enum_Shader_Mode>`\ )                                                                                                                                                                           |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                           | :ref:`set_node_position<class_VisualShader_method_set_node_position>`\ (\ type\: :ref:`Type<enum_VisualShader_Type>`, id\: :ref:`int<class_int>`, position\: :ref:`Vector2<class_Vector2>`\ )                                                                             |
+------------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **Type**: `🔗`




A vertex shader, operating on vertices.




A fragment shader, operating on fragments (pixels).




A shader for light calculations.




A function for the "start" stage of particle shader.




A function for the "process" stage of particle shader.




A function for the "collide" stage (particle collision handler) of particle shader.




A function for the "start" stage of particle shader, with customized output.




A function for the "process" stage of particle shader, with customized output.




A shader for 3D environment's sky.




A compute shader that runs for each froxel of the volumetric fog map.




A shader used to process blit calls to a DrawableTexture.




Represents the size of the `Type` enum.


----



enum **VaryingMode**: `🔗`




Varying is passed from `Vertex` function to `Fragment` and `Light` functions.




Varying is passed from `Fragment` function to `Light` function.




Represents the size of the `VaryingMode` enum.


----



enum **VaryingType**: `🔗`




Varying is of type [float](class_float.md).




Varying is of type [int](class_int.md).




Varying is of type unsigned [int](class_int.md).




Varying is of type [Vector2](class_vector2.md).




Varying is of type [Vector3](class_vector3.md).




Varying is of type [Vector4](class_vector4.md).




Varying is of type [bool](class_bool.md).




Varying is of type [Transform3D](class_transform3d.md).




Represents the size of the `VaryingType` enum.


----



## Constants




**NODE_ID_INVALID** = `-1` `🔗`

Indicates an invalid **VisualShader** node.



**NODE_ID_OUTPUT** = `0` `🔗`

Indicates an output node of **VisualShader**.


----



## Property Descriptions






- |void| **set_graph_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_graph_offset**\ (\ )

**Deprecated:** This property does nothing and always equals to zero.

Deprecated.


----



## Method Descriptions




|void| **add_node**\ (\ type\: `Type`, node\: [VisualShaderNode](class_visualshadernode.md), position\: [Vector2](class_vector2.md), id\: [int](class_int.md)\ ) `🔗`

Adds the specified `node` to the shader.


----



|void| **add_varying**\ (\ name\: [String](class_string.md), mode\: `VaryingMode`, type\: `VaryingType`\ ) `🔗`

Adds a new varying value node to the shader.


----



|void| **attach_node_to_frame**\ (\ type\: `Type`, id\: [int](class_int.md), frame\: [int](class_int.md)\ ) `🔗`

Attaches the given node to the given frame.


----




Returns `true` if the specified nodes and ports can be connected together.


----




Connects the specified nodes and ports.


----



|void| **connect_nodes_forced**\ (\ type\: `Type`, from_node\: [int](class_int.md), from_port\: [int](class_int.md), to_node\: [int](class_int.md), to_port\: [int](class_int.md)\ ) `🔗`

Connects the specified nodes and ports, even if they can't be connected. Such connection is invalid and will not function properly.


----



|void| **detach_node_from_frame**\ (\ type\: `Type`, id\: [int](class_int.md)\ ) `🔗`

Detaches the given node from the frame it is attached to.


----



|void| **disconnect_nodes**\ (\ type\: `Type`, from_node\: [int](class_int.md), from_port\: [int](class_int.md), to_node\: [int](class_int.md), to_port\: [int](class_int.md)\ ) `🔗`

Connects the specified nodes and ports.


----




Returns the shader node instance with specified `type` and `id`.


----




Returns the list of connected nodes with the specified type.


----




Returns the list of all nodes in the shader with the specified type.


----




Returns the position of the specified node within the shader graph.


----




Returns next valid node ID that can be added to the shader graph.


----




Returns `true` if the shader has a varying with the given `name`.


----




Returns `true` if the specified node and port connection exist.


----



|void| **remove_node**\ (\ type\: `Type`, id\: [int](class_int.md)\ ) `🔗`

Removes the specified node from the shader.


----



|void| **remove_varying**\ (\ name\: [String](class_string.md)\ ) `🔗`

Removes a varying value node with the given `name`. Prints an error if a node with this name is not found.


----



|void| **replace_node**\ (\ type\: `Type`, id\: [int](class_int.md), new_class\: [StringName](class_stringname.md)\ ) `🔗`

Replaces the specified node with a node of new class type.


----



|void| **set_mode**\ (\ mode\: [Mode](class_shader.md)\ ) `🔗`

Sets the mode of this shader.


----



|void| **set_node_position**\ (\ type\: `Type`, id\: [int](class_int.md), position\: [Vector2](class_vector2.md)\ ) `🔗`

Sets the position of the specified node.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Shader](class_shader.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [VisualShaderNode](class_visualshadernode.md) · [Vector2](class_vector2.md) · [int](class_int.md) · [String](class_string.md) · [bool](class_bool.md) · [@GlobalScope](class_@globalscope.md) · [Array](class_array.md) · [Dictionary](class_dictionary.md) · [PackedInt32Array](class_packedint32array.md) · [StringName](class_stringname.md) · [float](class_float.md) · [Vector3](class_vector3.md) · [Vector4](class_vector4.md) · [Transform3D](class_transform3d.md) · [Using VisualShaders](../tutorials/shaders/visual_shaders.md)
