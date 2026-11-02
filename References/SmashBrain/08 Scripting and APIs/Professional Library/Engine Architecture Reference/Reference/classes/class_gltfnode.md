---
title: "Godot 4.7 - GLTFNode"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gltfnode.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gltfnode.rst) · [Unmodified local source](../../Source%20Files/classes/class_gltfnode.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GLTFNode


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

glTF node class.



## Description


Represents a glTF node. glTF nodes may have names, transforms, children (other glTF nodes), and more specialized properties (represented by their own classes).

glTF nodes generally exist inside of [GLTFState](class_gltfstate.md) which represents all data of a glTF file. Most of GLTFNode's properties are indices of other data in the glTF file. You can extend a glTF node with additional properties by using `get_additional_data()` and `set_additional_data()`.



## Tutorials


- [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)

- [glTF scene and node spec](https://github.com/KhronosGroup/glTF-Tutorials/blob/master/gltfTutorial/gltfTutorial_004_ScenesNodes.md")



## Properties




```text
+-------------------------------------------------+-------------------------------------------------------------+-----------------------------------------------------+
| :ref:`int<class_int>`                           | :ref:`camera<class_GLTFNode_property_camera>`               | ``-1``                                              |
+-------------------------------------------------+-------------------------------------------------------------+-----------------------------------------------------+
| :ref:`PackedInt32Array<class_PackedInt32Array>` | :ref:`children<class_GLTFNode_property_children>`           | ``PackedInt32Array()``                              |
+-------------------------------------------------+-------------------------------------------------------------+-----------------------------------------------------+
| :ref:`int<class_int>`                           | :ref:`height<class_GLTFNode_property_height>`               | ``-1``                                              |
+-------------------------------------------------+-------------------------------------------------------------+-----------------------------------------------------+
| :ref:`int<class_int>`                           | :ref:`light<class_GLTFNode_property_light>`                 | ``-1``                                              |
+-------------------------------------------------+-------------------------------------------------------------+-----------------------------------------------------+
| :ref:`int<class_int>`                           | :ref:`mesh<class_GLTFNode_property_mesh>`                   | ``-1``                                              |
+-------------------------------------------------+-------------------------------------------------------------+-----------------------------------------------------+
| :ref:`String<class_String>`                     | :ref:`original_name<class_GLTFNode_property_original_name>` | ``""``                                              |
+-------------------------------------------------+-------------------------------------------------------------+-----------------------------------------------------+
| :ref:`int<class_int>`                           | :ref:`parent<class_GLTFNode_property_parent>`               | ``-1``                                              |
+-------------------------------------------------+-------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                   | :ref:`position<class_GLTFNode_property_position>`           | ``Vector3(0, 0, 0)``                                |
+-------------------------------------------------+-------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Quaternion<class_Quaternion>`             | :ref:`rotation<class_GLTFNode_property_rotation>`           | ``Quaternion(0, 0, 0, 1)``                          |
+-------------------------------------------------+-------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                   | :ref:`scale<class_GLTFNode_property_scale>`                 | ``Vector3(1, 1, 1)``                                |
+-------------------------------------------------+-------------------------------------------------------------+-----------------------------------------------------+
| :ref:`int<class_int>`                           | :ref:`skeleton<class_GLTFNode_property_skeleton>`           | ``-1``                                              |
+-------------------------------------------------+-------------------------------------------------------------+-----------------------------------------------------+
| :ref:`int<class_int>`                           | :ref:`skin<class_GLTFNode_property_skin>`                   | ``-1``                                              |
+-------------------------------------------------+-------------------------------------------------------------+-----------------------------------------------------+
| :ref:`bool<class_bool>`                         | :ref:`visible<class_GLTFNode_property_visible>`             | ``true``                                            |
+-------------------------------------------------+-------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>`           | :ref:`xform<class_GLTFNode_property_xform>`                 | ``Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)`` |
+-------------------------------------------------+-------------------------------------------------------------+-----------------------------------------------------+
```




## Methods




```text
+---------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                          | :ref:`append_child_index<class_GLTFNode_method_append_child_index>`\ (\ child_index\: :ref:`int<class_int>`\ )                                                                     |
+---------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`   | :ref:`get_additional_data<class_GLTFNode_method_get_additional_data>`\ (\ extension_name\: :ref:`StringName<class_StringName>`\ )                                                  |
+---------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`NodePath<class_NodePath>` | :ref:`get_scene_node_path<class_GLTFNode_method_get_scene_node_path>`\ (\ gltf_state\: :ref:`GLTFState<class_GLTFState>`, handle_skeletons\: :ref:`bool<class_bool>` = true\ )     |
+---------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                          | :ref:`set_additional_data<class_GLTFNode_method_set_additional_data>`\ (\ extension_name\: :ref:`StringName<class_StringName>`, additional_data\: :ref:`Variant<class_Variant>`\ ) |
+---------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_camera**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_camera**\ (\ )

If this glTF node is a camera, the index of the [GLTFCamera](class_gltfcamera.md) in the [GLTFState](class_gltfstate.md) that describes the camera's properties. If `-1`, this node is not a camera.


----





- |void| **set_children**\ (\ value\: [PackedInt32Array](class_packedint32array.md)\ )
- [PackedInt32Array](class_packedint32array.md) **get_children**\ (\ )

The indices of the child nodes in the [GLTFState](class_gltfstate.md). If this glTF node has no children, this will be an empty array.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedInt32Array](class_packedint32array.md) for more details.


----





- |void| **set_height**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_height**\ (\ )

How deep into the node hierarchy this node is. A root node will have a height of 0, its children will have a height of 1, and so on. If -1, the height has not been calculated.


----





- |void| **set_light**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_light**\ (\ )

If this glTF node is a light, the index of the [GLTFLight](class_gltflight.md) in the [GLTFState](class_gltfstate.md) that describes the light's properties. If -1, this node is not a light.


----





- |void| **set_mesh**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_mesh**\ (\ )

If this glTF node is a mesh, the index of the [GLTFMesh](class_gltfmesh.md) in the [GLTFState](class_gltfstate.md) that describes the mesh's properties. If -1, this node is not a mesh.


----





- |void| **set_original_name**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_original_name**\ (\ )

The original name of the node.


----





- |void| **set_parent**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_parent**\ (\ )

The index of the parent node in the [GLTFState](class_gltfstate.md). If -1, this node is a root node.


----





- |void| **set_position**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_position**\ (\ )

The position of the glTF node relative to its parent.


----





- |void| **set_rotation**\ (\ value\: [Quaternion](class_quaternion.md)\ )
- [Quaternion](class_quaternion.md) **get_rotation**\ (\ )

The rotation of the glTF node relative to its parent.


----





- |void| **set_scale**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_scale**\ (\ )

The scale of the glTF node relative to its parent.


----





- |void| **set_skeleton**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_skeleton**\ (\ )

If this glTF node has a skeleton, the index of the [GLTFSkeleton](class_gltfskeleton.md) in the [GLTFState](class_gltfstate.md) that describes the skeleton's properties. If -1, this node does not have a skeleton.


----





- |void| **set_skin**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_skin**\ (\ )

If this glTF node has a skin, the index of the [GLTFSkin](class_gltfskin.md) in the [GLTFState](class_gltfstate.md) that describes the skin's properties. If -1, this node does not have a skin.


----





- |void| **set_visible**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_visible**\ (\ )

If `true`, the GLTF node is visible. If `false`, the GLTF node is not visible. This is converted to the [Node3D.visible](class_node3d.md) property in the Godot scene, and is exported to `KHR_node_visibility` when `false`.


----





- |void| **set_xform**\ (\ value\: [Transform3D](class_transform3d.md)\ )
- [Transform3D](class_transform3d.md) **get_xform**\ (\ )

The transform of the glTF node relative to its parent. This property is usually unused since the position, rotation, and scale properties are preferred.


----



## Method Descriptions




|void| **append_child_index**\ (\ child_index\: [int](class_int.md)\ ) `🔗`

Appends the given child node index to the `children` array.


----




Gets additional arbitrary data in this **GLTFNode** instance. This can be used to keep per-node state data in [GLTFDocumentExtension](class_gltfdocumentextension.md) classes, which is important because they are stateless.

The argument should be the [GLTFDocumentExtension](class_gltfdocumentextension.md) name (does not have to match the extension name in the glTF file), and the return value can be anything you set. If nothing was set, the return value is `null`.


----




Returns the [NodePath](class_nodepath.md) that this GLTF node will have in the Godot scene tree after being imported. This is useful when importing glTF object model pointers with [GLTFObjectModelProperty](class_gltfobjectmodelproperty.md), for handling extensions such as `KHR_animation_pointer` or `KHR_interactivity`.

If `handle_skeletons` is `true`, paths to skeleton bone glTF nodes will be resolved properly. For example, a path that would be `^"A/B/C/Bone1/Bone2/Bone3"` if `false` will become `^"A/B/C/Skeleton3D:Bone3"`.


----



|void| **set_additional_data**\ (\ extension_name\: [StringName](class_stringname.md), additional_data\: [Variant](class_variant.md)\ ) `🔗`

Sets additional arbitrary data in this **GLTFNode** instance. This can be used to keep per-node state data in [GLTFDocumentExtension](class_gltfdocumentextension.md) classes, which is important because they are stateless.

The first argument should be the [GLTFDocumentExtension](class_gltfdocumentextension.md) name (does not have to match the extension name in the glTF file), and the second argument can be anything you want.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [GLTFState](class_gltfstate.md) · [int](class_int.md) · [PackedInt32Array](class_packedint32array.md) · [String](class_string.md) · [Vector3](class_vector3.md) · [Quaternion](class_quaternion.md) · [bool](class_bool.md) · [Transform3D](class_transform3d.md) · [Variant](class_variant.md) · [StringName](class_stringname.md) · [NodePath](class_nodepath.md) · [GLTFCamera](class_gltfcamera.md) · [GLTFLight](class_gltflight.md) · [GLTFMesh](class_gltfmesh.md) · [GLTFSkeleton](class_gltfskeleton.md) · [GLTFSkin](class_gltfskin.md) · [Node3D](class_node3d.md) · [GLTFDocumentExtension](class_gltfdocumentextension.md) · [GLTFObjectModelProperty](class_gltfobjectmodelproperty.md) · [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)
