---
title: "Godot 4.7 - VisualShaderNodeGroupBase"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visualshadernodegroupbase.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visualshadernodegroupbase.rst) · [Unmodified local source](../../Source%20Files/classes/class_visualshadernodegroupbase.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisualShaderNodeGroupBase


**Inherits:** [VisualShaderNodeResizableBase](https://docs.godotengine.org/en/4.7/classes/class_visualshadernoderesizablebase.html) **<** [VisualShaderNode](class_visualshadernode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [VisualShaderNodeExpression](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodeexpression.html)

Base class for a family of nodes with variable number of input and output ports within the visual shader graph.



## Description


Currently, has no direct usage, use the derived classes instead.



## Methods




```text
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`add_input_port<class_VisualShaderNodeGroupBase_method_add_input_port>`\ (\ id\: :ref:`int<class_int>`, type\: :ref:`int<class_int>`, name\: :ref:`String<class_String>`\ )   |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`add_output_port<class_VisualShaderNodeGroupBase_method_add_output_port>`\ (\ id\: :ref:`int<class_int>`, type\: :ref:`int<class_int>`, name\: :ref:`String<class_String>`\ ) |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`clear_input_ports<class_VisualShaderNodeGroupBase_method_clear_input_ports>`\ (\ )                                                                                           |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`clear_output_ports<class_VisualShaderNodeGroupBase_method_clear_output_ports>`\ (\ )                                                                                         |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`       | :ref:`get_free_input_port_id<class_VisualShaderNodeGroupBase_method_get_free_input_port_id>`\ (\ ) |const|                                                                         |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`       | :ref:`get_free_output_port_id<class_VisualShaderNodeGroupBase_method_get_free_output_port_id>`\ (\ ) |const|                                                                       |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`       | :ref:`get_input_port_count<class_VisualShaderNodeGroupBase_method_get_input_port_count>`\ (\ ) |const|                                                                             |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`get_inputs<class_VisualShaderNodeGroupBase_method_get_inputs>`\ (\ ) |const|                                                                                                 |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`       | :ref:`get_output_port_count<class_VisualShaderNodeGroupBase_method_get_output_port_count>`\ (\ ) |const|                                                                           |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`get_outputs<class_VisualShaderNodeGroupBase_method_get_outputs>`\ (\ ) |const|                                                                                               |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`     | :ref:`has_input_port<class_VisualShaderNodeGroupBase_method_has_input_port>`\ (\ id\: :ref:`int<class_int>`\ ) |const|                                                             |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`     | :ref:`has_output_port<class_VisualShaderNodeGroupBase_method_has_output_port>`\ (\ id\: :ref:`int<class_int>`\ ) |const|                                                           |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`     | :ref:`is_valid_port_name<class_VisualShaderNodeGroupBase_method_is_valid_port_name>`\ (\ name\: :ref:`String<class_String>`\ ) |const|                                             |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`remove_input_port<class_VisualShaderNodeGroupBase_method_remove_input_port>`\ (\ id\: :ref:`int<class_int>`\ )                                                               |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`remove_output_port<class_VisualShaderNodeGroupBase_method_remove_output_port>`\ (\ id\: :ref:`int<class_int>`\ )                                                             |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`set_input_port_name<class_VisualShaderNodeGroupBase_method_set_input_port_name>`\ (\ id\: :ref:`int<class_int>`, name\: :ref:`String<class_String>`\ )                       |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`set_input_port_type<class_VisualShaderNodeGroupBase_method_set_input_port_type>`\ (\ id\: :ref:`int<class_int>`, type\: :ref:`int<class_int>`\ )                             |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`set_inputs<class_VisualShaderNodeGroupBase_method_set_inputs>`\ (\ inputs\: :ref:`String<class_String>`\ )                                                                   |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`set_output_port_name<class_VisualShaderNodeGroupBase_method_set_output_port_name>`\ (\ id\: :ref:`int<class_int>`, name\: :ref:`String<class_String>`\ )                     |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`set_output_port_type<class_VisualShaderNodeGroupBase_method_set_output_port_type>`\ (\ id\: :ref:`int<class_int>`, type\: :ref:`int<class_int>`\ )                           |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`set_outputs<class_VisualShaderNodeGroupBase_method_set_outputs>`\ (\ outputs\: :ref:`String<class_String>`\ )                                                                |
+-----------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions




|void| **add_input_port**\ (\ id\: [int](class_int.md), type\: [int](class_int.md), name\: [String](class_string.md)\ ) `🔗`

Adds an input port with the specified `type` (see [PortType](class_visualshadernode.md)) and `name`.


----



|void| **add_output_port**\ (\ id\: [int](class_int.md), type\: [int](class_int.md), name\: [String](class_string.md)\ ) `🔗`

Adds an output port with the specified `type` (see [PortType](class_visualshadernode.md)) and `name`.


----



|void| **clear_input_ports**\ (\ ) `🔗`

Removes all previously specified input ports.


----



|void| **clear_output_ports**\ (\ ) `🔗`

Removes all previously specified output ports.


----




Returns a free input port ID which can be used in `add_input_port()`.


----




Returns a free output port ID which can be used in `add_output_port()`.


----




Returns the number of input ports in use. Alternative for `get_free_input_port_id()`.


----




Returns a [String](class_string.md) description of the input ports as a colon-separated list using the format `id,type,name;` (see `add_input_port()`).


----




Returns the number of output ports in use. Alternative for `get_free_output_port_id()`.


----




Returns a [String](class_string.md) description of the output ports as a colon-separated list using the format `id,type,name;` (see `add_output_port()`).


----




Returns `true` if the specified input port exists.


----




Returns `true` if the specified output port exists.


----




Returns `true` if the specified port name does not override an existed port name and is valid within the shader.


----



|void| **remove_input_port**\ (\ id\: [int](class_int.md)\ ) `🔗`

Removes the specified input port.


----



|void| **remove_output_port**\ (\ id\: [int](class_int.md)\ ) `🔗`

Removes the specified output port.


----



|void| **set_input_port_name**\ (\ id\: [int](class_int.md), name\: [String](class_string.md)\ ) `🔗`

Renames the specified input port.


----



|void| **set_input_port_type**\ (\ id\: [int](class_int.md), type\: [int](class_int.md)\ ) `🔗`

Sets the specified input port's type (see [PortType](class_visualshadernode.md)).


----



|void| **set_inputs**\ (\ inputs\: [String](class_string.md)\ ) `🔗`

Defines all input ports using a [String](class_string.md) formatted as a colon-separated list: `id,type,name;` (see `add_input_port()`).


----



|void| **set_output_port_name**\ (\ id\: [int](class_int.md), name\: [String](class_string.md)\ ) `🔗`

Renames the specified output port.


----



|void| **set_output_port_type**\ (\ id\: [int](class_int.md), type\: [int](class_int.md)\ ) `🔗`

Sets the specified output port's type (see [PortType](class_visualshadernode.md)).


----



|void| **set_outputs**\ (\ outputs\: [String](class_string.md)\ ) `🔗`

Defines all output ports using a [String](class_string.md) formatted as a colon-separated list: `id,type,name;` (see `add_output_port()`).

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualShaderNode](class_visualshadernode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [int](class_int.md) · [String](class_string.md) · [bool](class_bool.md)
