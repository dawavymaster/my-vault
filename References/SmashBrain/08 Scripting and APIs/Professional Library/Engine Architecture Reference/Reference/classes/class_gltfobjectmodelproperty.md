---
title: "Godot 4.7 - GLTFObjectModelProperty"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gltfobjectmodelproperty.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gltfobjectmodelproperty.rst) · [Unmodified local source](../../Source%20Files/classes/class_gltfobjectmodelproperty.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GLTFObjectModelProperty


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Describes how to access a property as defined in the glTF object model.



## Description


GLTFObjectModelProperty defines a mapping between a property in the glTF object model and a NodePath in the Godot scene tree. This can be used to animate properties in a glTF file using the `KHR_animation_pointer` extension, or to access them through an engine-agnostic script such as a behavior graph as defined by the `KHR_interactivity` extension.

The glTF property is identified by JSON pointer(s) stored in `json_pointers`, while the Godot property it maps to is defined by `node_paths`. In most cases `json_pointers` and `node_paths` will each only have one item, but in some cases a single glTF JSON pointer will map to multiple Godot properties, or a single Godot property will be mapped to multiple glTF JSON pointers, or it might be a many-to-many relationship.

\ [Expression](class_expression.md) objects can be used to define conversions between the data, such as when glTF defines an angle in radians and Godot uses degrees. The `object_model_type` property defines the type of data stored in the glTF file as defined by the object model, see `GLTFObjectModelType` for possible values.



## Tutorials


- [GLTF Object Model](https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/ObjectModel.adoc)

- [KHR_animation_pointer GLTF extension](https://github.com/KhronosGroup/glTF/tree/main/extensions/2.0/Khronos/KHR_animation_pointer)



## Properties




```text
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+--------+
| :ref:`Expression<class_Expression>`                                            | :ref:`gltf_to_godot_expression<class_GLTFObjectModelProperty_property_gltf_to_godot_expression>` |        |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+--------+
| :ref:`Expression<class_Expression>`                                            | :ref:`godot_to_gltf_expression<class_GLTFObjectModelProperty_property_godot_to_gltf_expression>` |        |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+--------+
| :ref:`Array<class_Array>`\[:ref:`PackedStringArray<class_PackedStringArray>`\] | :ref:`json_pointers<class_GLTFObjectModelProperty_property_json_pointers>`                       | ``[]`` |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+--------+
| :ref:`Array<class_Array>`\[:ref:`NodePath<class_NodePath>`\]                   | :ref:`node_paths<class_GLTFObjectModelProperty_property_node_paths>`                             | ``[]`` |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+--------+
| :ref:`GLTFObjectModelType<enum_GLTFObjectModelProperty_GLTFObjectModelType>`   | :ref:`object_model_type<class_GLTFObjectModelProperty_property_object_model_type>`               | ``0``  |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+--------+
| :ref:`Variant.Type<enum_@GlobalScope_Variant.Type>`                            | :ref:`variant_type<class_GLTFObjectModelProperty_property_variant_type>`                         | ``0``  |
+--------------------------------------------------------------------------------+--------------------------------------------------------------------------------------------------+--------+
```




## Methods




```text
+-------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`append_node_path<class_GLTFObjectModelProperty_method_append_node_path>`\ (\ node_path\: :ref:`NodePath<class_NodePath>`\ )                                                                                                         |
+-------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`append_path_to_property<class_GLTFObjectModelProperty_method_append_path_to_property>`\ (\ node_path\: :ref:`NodePath<class_NodePath>`, prop_name\: :ref:`StringName<class_StringName>`\ )                                          |
+-------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`GLTFAccessorType<enum_GLTFAccessor_GLTFAccessorType>` | :ref:`get_accessor_type<class_GLTFObjectModelProperty_method_get_accessor_type>`\ (\ ) |const|                                                                                                                                            |
+-------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                     | :ref:`has_json_pointers<class_GLTFObjectModelProperty_method_has_json_pointers>`\ (\ ) |const|                                                                                                                                            |
+-------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                     | :ref:`has_node_paths<class_GLTFObjectModelProperty_method_has_node_paths>`\ (\ ) |const|                                                                                                                                                  |
+-------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                      | :ref:`set_types<class_GLTFObjectModelProperty_method_set_types>`\ (\ variant_type\: :ref:`Variant.Type<enum_@GlobalScope_Variant.Type>`, obj_model_type\: :ref:`GLTFObjectModelType<enum_GLTFObjectModelProperty_GLTFObjectModelType>`\ ) |
+-------------------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **GLTFObjectModelType**: `🔗`




Unknown or not set object model type. If the object model type is set to this value, the real type still needs to be determined.




Object model type "bool". Represented in the glTF JSON as a boolean, and encoded in a [GLTFAccessor](class_gltfaccessor.md) as "SCALAR". When encoded in an accessor, a value of `0` is `false`, and any other value is `true`.




Object model type "float". Represented in the glTF JSON as a number, and encoded in a [GLTFAccessor](class_gltfaccessor.md) as "SCALAR".




Object model type "float\[\]". Represented in the glTF JSON as an array of numbers, and encoded in a [GLTFAccessor](class_gltfaccessor.md) as "SCALAR".




Object model type "float2". Represented in the glTF JSON as an array of two numbers, and encoded in a [GLTFAccessor](class_gltfaccessor.md) as "VEC2".




Object model type "float3". Represented in the glTF JSON as an array of three numbers, and encoded in a [GLTFAccessor](class_gltfaccessor.md) as "VEC3".




Object model type "float4". Represented in the glTF JSON as an array of four numbers, and encoded in a [GLTFAccessor](class_gltfaccessor.md) as "VEC4".




Object model type "float2x2". Represented in the glTF JSON as an array of four numbers, and encoded in a [GLTFAccessor](class_gltfaccessor.md) as "MAT2".




Object model type "float3x3". Represented in the glTF JSON as an array of nine numbers, and encoded in a [GLTFAccessor](class_gltfaccessor.md) as "MAT3".




Object model type "float4x4". Represented in the glTF JSON as an array of sixteen numbers, and encoded in a [GLTFAccessor](class_gltfaccessor.md) as "MAT4".




Object model type "int". Represented in the glTF JSON as a number, and encoded in a [GLTFAccessor](class_gltfaccessor.md) as "SCALAR". The range of values is limited to signed integers. For `KHR_interactivity`, only 32-bit integers are supported.


----



## Property Descriptions






- |void| **set_gltf_to_godot_expression**\ (\ value\: [Expression](class_expression.md)\ )
- [Expression](class_expression.md) **get_gltf_to_godot_expression**\ (\ )

If set, this [Expression](class_expression.md) will be used to convert the property value from the glTF object model to the value expected by the Godot property. This is useful when the glTF object model uses a different unit system, or when the data needs to be transformed in some way. If `null`, the value will be copied as-is.


----





- |void| **set_godot_to_gltf_expression**\ (\ value\: [Expression](class_expression.md)\ )
- [Expression](class_expression.md) **get_godot_to_gltf_expression**\ (\ )

If set, this [Expression](class_expression.md) will be used to convert the property value from the Godot property to the value expected by the glTF object model. This is useful when the glTF object model uses a different unit system, or when the data needs to be transformed in some way. If `null`, the value will be copied as-is.


----





- |void| **set_json_pointers**\ (\ value\: [Array](class_array.md)\[[PackedStringArray](class_packedstringarray.md)\]\ )
- [Array](class_array.md)\[[PackedStringArray](class_packedstringarray.md)\] **get_json_pointers**\ (\ )

The glTF object model JSON pointers used to identify the property in the glTF object model. In most cases, there will be only one item in this array, but specific cases may require multiple pointers. The items are themselves arrays which represent the JSON pointer split into its components.


----





- |void| **set_node_paths**\ (\ value\: [Array](class_array.md)\[[NodePath](class_nodepath.md)\]\ )
- [Array](class_array.md)\[[NodePath](class_nodepath.md)\] **get_node_paths**\ (\ )

An array of [NodePath](class_nodepath.md)\ s that point to a property, or multiple properties, in the Godot scene tree. On import, this will either be set by [GLTFDocument](class_gltfdocument.md), or by a [GLTFDocumentExtension](class_gltfdocumentextension.md) class. For simple cases, use `append_path_to_property()` to add properties to this array.

In most cases `node_paths` will only have one item, but in some cases a single glTF JSON pointer will map to multiple Godot properties. For example, a [GLTFCamera](class_gltfcamera.md) or [GLTFLight](class_gltflight.md) used on multiple glTF nodes will be represented by multiple Godot nodes.


----





- |void| **set_object_model_type**\ (\ value\: `GLTFObjectModelType`\ )
- `GLTFObjectModelType` **get_object_model_type**\ (\ )

The type of data stored in the glTF file as defined by the object model. This is a superset of the available accessor types, and determines the accessor type.


----





- |void| **set_variant_type**\ (\ value\: [Variant.Type](class_@globalscope.md)\ )
- [Variant.Type](class_@globalscope.md) **get_variant_type**\ (\ )

The type of data stored in the Godot property. This is the type of the property that the `node_paths` point to.


----



## Method Descriptions




|void| **append_node_path**\ (\ node_path\: [NodePath](class_nodepath.md)\ ) `🔗`

Appends a [NodePath](class_nodepath.md) to `node_paths`. This can be used by [GLTFDocumentExtension](class_gltfdocumentextension.md) classes to define how a glTF object model property maps to a Godot property, or multiple Godot properties. Prefer using `append_path_to_property()` for simple cases. Be sure to also call `set_types()` once (the order does not matter).


----



|void| **append_path_to_property**\ (\ node_path\: [NodePath](class_nodepath.md), prop_name\: [StringName](class_stringname.md)\ ) `🔗`

High-level wrapper over `append_node_path()` that handles the most common cases. It constructs a new [NodePath](class_nodepath.md) using `node_path` as a base and appends `prop_name` to the subpath. Be sure to also call `set_types()` once (the order does not matter).


----




The GLTF accessor type associated with this property's `object_model_type`. See [GLTFAccessor.accessor_type](class_gltfaccessor.md) for possible values, and see `GLTFObjectModelType` for how the object model type maps to accessor types.


----




Returns `true` if `json_pointers` is not empty. This is used during export to determine if a **GLTFObjectModelProperty** can handle converting a Godot property to a glTF object model property.


----




Returns `true` if `node_paths` is not empty. This is used during import to determine if a **GLTFObjectModelProperty** can handle converting a glTF object model property to a Godot property.


----



|void| **set_types**\ (\ variant_type\: [Variant.Type](class_@globalscope.md), obj_model_type\: `GLTFObjectModelType`\ ) `🔗`

Sets the `variant_type` and `object_model_type` properties. This is a convenience method to set both properties at once, since they are almost always known at the same time. This method should be called once. Calling it again with the same values will have no effect.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Expression](class_expression.md) · [Array](class_array.md) · [PackedStringArray](class_packedstringarray.md) · [NodePath](class_nodepath.md) · [@GlobalScope](class_@globalscope.md) · [StringName](class_stringname.md) · [GLTFAccessor](class_gltfaccessor.md) · [bool](class_bool.md) · [GLTFDocument](class_gltfdocument.md) · [GLTFDocumentExtension](class_gltfdocumentextension.md) · [GLTFCamera](class_gltfcamera.md) · [GLTFLight](class_gltflight.md)
