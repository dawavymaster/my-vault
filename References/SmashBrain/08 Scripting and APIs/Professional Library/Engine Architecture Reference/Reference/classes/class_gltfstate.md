---
title: "Godot 4.7 - GLTFState"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gltfstate.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gltfstate.rst) · [Unmodified local source](../../Source%20Files/classes/class_gltfstate.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GLTFState


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [FBXState](https://docs.godotengine.org/en/4.7/classes/class_fbxstate.html)

Represents all data of a glTF file.



## Description


Contains all nodes and resources of a glTF file. This is used by [GLTFDocument](class_gltfdocument.md) as data storage, which allows [GLTFDocument](class_gltfdocument.md) and all [GLTFDocumentExtension](class_gltfdocumentextension.md) classes to remain stateless.

GLTFState can be populated by [GLTFDocument](class_gltfdocument.md) reading a file or by converting a Godot scene. Then the data can either be used to create a Godot scene or save to a glTF file. The code that converts to/from a Godot scene can be intercepted at arbitrary points by [GLTFDocumentExtension](class_gltfdocumentextension.md) classes. This allows for custom data to be stored in the glTF file or for custom data to be converted to/from Godot nodes.



## Tutorials


- [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)

- [glTF asset header schema](https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/schema/asset.schema.json)



## Properties




```text
+----------------------------------------------------------------------------+------------------------------------------------------------------------------------+------------------------+
| :ref:`float<class_float>`                                                  | :ref:`bake_fps<class_GLTFState_property_bake_fps>`                                 | ``30.0``               |
+----------------------------------------------------------------------------+------------------------------------------------------------------------------------+------------------------+
| :ref:`String<class_String>`                                                | :ref:`base_path<class_GLTFState_property_base_path>`                               | ``""``                 |
+----------------------------------------------------------------------------+------------------------------------------------------------------------------------+------------------------+
| :ref:`Array<class_Array>`\[:ref:`PackedByteArray<class_PackedByteArray>`\] | :ref:`buffers<class_GLTFState_property_buffers>`                                   | ``[]``                 |
+----------------------------------------------------------------------------+------------------------------------------------------------------------------------+------------------------+
| :ref:`String<class_String>`                                                | :ref:`copyright<class_GLTFState_property_copyright>`                               | ``""``                 |
+----------------------------------------------------------------------------+------------------------------------------------------------------------------------+------------------------+
| :ref:`bool<class_bool>`                                                    | :ref:`create_animations<class_GLTFState_property_create_animations>`               | ``true``               |
+----------------------------------------------------------------------------+------------------------------------------------------------------------------------+------------------------+
| :ref:`String<class_String>`                                                | :ref:`filename<class_GLTFState_property_filename>`                                 | ``""``                 |
+----------------------------------------------------------------------------+------------------------------------------------------------------------------------+------------------------+
| :ref:`PackedByteArray<class_PackedByteArray>`                              | :ref:`glb_data<class_GLTFState_property_glb_data>`                                 | ``PackedByteArray()``  |
+----------------------------------------------------------------------------+------------------------------------------------------------------------------------+------------------------+
| :ref:`HandleBinaryImageMode<enum_GLTFState_HandleBinaryImageMode>`         | :ref:`handle_binary_image_mode<class_GLTFState_property_handle_binary_image_mode>` | ``1``                  |
+----------------------------------------------------------------------------+------------------------------------------------------------------------------------+------------------------+
| :ref:`bool<class_bool>`                                                    | :ref:`import_as_skeleton_bones<class_GLTFState_property_import_as_skeleton_bones>` | ``false``              |
+----------------------------------------------------------------------------+------------------------------------------------------------------------------------+------------------------+
| :ref:`Dictionary<class_Dictionary>`                                        | :ref:`json<class_GLTFState_property_json>`                                         | ``{}``                 |
+----------------------------------------------------------------------------+------------------------------------------------------------------------------------+------------------------+
| :ref:`int<class_int>`                                                      | :ref:`major_version<class_GLTFState_property_major_version>`                       | ``0``                  |
+----------------------------------------------------------------------------+------------------------------------------------------------------------------------+------------------------+
| :ref:`int<class_int>`                                                      | :ref:`minor_version<class_GLTFState_property_minor_version>`                       | ``0``                  |
+----------------------------------------------------------------------------+------------------------------------------------------------------------------------+------------------------+
| :ref:`PackedInt32Array<class_PackedInt32Array>`                            | :ref:`root_nodes<class_GLTFState_property_root_nodes>`                             | ``PackedInt32Array()`` |
+----------------------------------------------------------------------------+------------------------------------------------------------------------------------+------------------------+
| :ref:`String<class_String>`                                                | :ref:`scene_name<class_GLTFState_property_scene_name>`                             | ``""``                 |
+----------------------------------------------------------------------------+------------------------------------------------------------------------------------+------------------------+
| :ref:`bool<class_bool>`                                                    | :ref:`use_named_skin_binds<class_GLTFState_property_use_named_skin_binds>`         | ``false``              |
+----------------------------------------------------------------------------+------------------------------------------------------------------------------------+------------------------+
```




## Methods




```text
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`add_used_extension<class_GLTFState_method_add_used_extension>`\ (\ extension_name\: :ref:`String<class_String>`, required\: :ref:`bool<class_bool>`\ )                                               |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                                            | :ref:`append_data_to_buffers<class_GLTFState_method_append_data_to_buffers>`\ (\ data\: :ref:`PackedByteArray<class_PackedByteArray>`, deduplication\: :ref:`bool<class_bool>`\ )                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                                            | :ref:`append_gltf_node<class_GLTFState_method_append_gltf_node>`\ (\ gltf_node\: :ref:`GLTFNode<class_GLTFNode>`, godot_scene_node\: :ref:`Node<class_Node>`, parent_node_index\: :ref:`int<class_int>`\ ) |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`GLTFAccessor<class_GLTFAccessor>`\]             | :ref:`get_accessors<class_GLTFState_method_get_accessors>`\ (\ ) |const|                                                                                                                                   |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`                                                    | :ref:`get_additional_data<class_GLTFState_method_get_additional_data>`\ (\ extension_name\: :ref:`StringName<class_StringName>`\ ) |const|                                                                 |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`AnimationPlayer<class_AnimationPlayer>`                                    | :ref:`get_animation_player<class_GLTFState_method_get_animation_player>`\ (\ anim_player_index\: :ref:`int<class_int>`\ ) |const|                                                                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                                            | :ref:`get_animation_players_count<class_GLTFState_method_get_animation_players_count>`\ (\ anim_player_index\: :ref:`int<class_int>`\ ) |const|                                                            |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`GLTFAnimation<class_GLTFAnimation>`\]           | :ref:`get_animations<class_GLTFState_method_get_animations>`\ (\ ) |const|                                                                                                                                 |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`GLTFBufferView<class_GLTFBufferView>`\]         | :ref:`get_buffer_views<class_GLTFState_method_get_buffer_views>`\ (\ ) |const|                                                                                                                             |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`GLTFCamera<class_GLTFCamera>`\]                 | :ref:`get_cameras<class_GLTFState_method_get_cameras>`\ (\ ) |const|                                                                                                                                       |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                                            | :ref:`get_handle_binary_image<class_GLTFState_method_get_handle_binary_image>`\ (\ ) |const|                                                                                                               |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Texture2D<class_Texture2D>`\]                   | :ref:`get_images<class_GLTFState_method_get_images>`\ (\ ) |const|                                                                                                                                         |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`GLTFLight<class_GLTFLight>`\]                   | :ref:`get_lights<class_GLTFState_method_get_lights>`\ (\ ) |const|                                                                                                                                         |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Material<class_Material>`\]                     | :ref:`get_materials<class_GLTFState_method_get_materials>`\ (\ ) |const|                                                                                                                                   |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`GLTFMesh<class_GLTFMesh>`\]                     | :ref:`get_meshes<class_GLTFState_method_get_meshes>`\ (\ ) |const|                                                                                                                                         |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                                                            | :ref:`get_node_index<class_GLTFState_method_get_node_index>`\ (\ scene_node\: :ref:`Node<class_Node>`\ ) |const|                                                                                           |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`GLTFNode<class_GLTFNode>`\]                     | :ref:`get_nodes<class_GLTFState_method_get_nodes>`\ (\ ) |const|                                                                                                                                           |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Node<class_Node>`                                                          | :ref:`get_scene_node<class_GLTFState_method_get_scene_node>`\ (\ gltf_node_index\: :ref:`int<class_int>`\ ) |const|                                                                                        |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`GLTFSkeleton<class_GLTFSkeleton>`\]             | :ref:`get_skeletons<class_GLTFState_method_get_skeletons>`\ (\ ) |const|                                                                                                                                   |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`GLTFSkin<class_GLTFSkin>`\]                     | :ref:`get_skins<class_GLTFState_method_get_skins>`\ (\ ) |const|                                                                                                                                           |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`GLTFTextureSampler<class_GLTFTextureSampler>`\] | :ref:`get_texture_samplers<class_GLTFState_method_get_texture_samplers>`\ (\ ) |const|                                                                                                                     |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`GLTFTexture<class_GLTFTexture>`\]               | :ref:`get_textures<class_GLTFState_method_get_textures>`\ (\ ) |const|                                                                                                                                     |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`String<class_String>`\]                         | :ref:`get_unique_animation_names<class_GLTFState_method_get_unique_animation_names>`\ (\ ) |const|                                                                                                         |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`String<class_String>`\]                         | :ref:`get_unique_names<class_GLTFState_method_get_unique_names>`\ (\ ) |const|                                                                                                                             |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`set_accessors<class_GLTFState_method_set_accessors>`\ (\ accessors\: :ref:`Array<class_Array>`\[:ref:`GLTFAccessor<class_GLTFAccessor>`\]\ )                                                         |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`set_additional_data<class_GLTFState_method_set_additional_data>`\ (\ extension_name\: :ref:`StringName<class_StringName>`, additional_data\: :ref:`Variant<class_Variant>`\ )                        |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`set_animations<class_GLTFState_method_set_animations>`\ (\ animations\: :ref:`Array<class_Array>`\[:ref:`GLTFAnimation<class_GLTFAnimation>`\]\ )                                                    |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`set_buffer_views<class_GLTFState_method_set_buffer_views>`\ (\ buffer_views\: :ref:`Array<class_Array>`\[:ref:`GLTFBufferView<class_GLTFBufferView>`\]\ )                                            |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`set_cameras<class_GLTFState_method_set_cameras>`\ (\ cameras\: :ref:`Array<class_Array>`\[:ref:`GLTFCamera<class_GLTFCamera>`\]\ )                                                                   |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`set_handle_binary_image<class_GLTFState_method_set_handle_binary_image>`\ (\ method\: :ref:`int<class_int>`\ )                                                                                       |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`set_images<class_GLTFState_method_set_images>`\ (\ images\: :ref:`Array<class_Array>`\[:ref:`Texture2D<class_Texture2D>`\]\ )                                                                        |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`set_lights<class_GLTFState_method_set_lights>`\ (\ lights\: :ref:`Array<class_Array>`\[:ref:`GLTFLight<class_GLTFLight>`\]\ )                                                                        |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`set_materials<class_GLTFState_method_set_materials>`\ (\ materials\: :ref:`Array<class_Array>`\[:ref:`Material<class_Material>`\]\ )                                                                 |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`set_meshes<class_GLTFState_method_set_meshes>`\ (\ meshes\: :ref:`Array<class_Array>`\[:ref:`GLTFMesh<class_GLTFMesh>`\]\ )                                                                          |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`set_nodes<class_GLTFState_method_set_nodes>`\ (\ nodes\: :ref:`Array<class_Array>`\[:ref:`GLTFNode<class_GLTFNode>`\]\ )                                                                             |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`set_skeletons<class_GLTFState_method_set_skeletons>`\ (\ skeletons\: :ref:`Array<class_Array>`\[:ref:`GLTFSkeleton<class_GLTFSkeleton>`\]\ )                                                         |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`set_skins<class_GLTFState_method_set_skins>`\ (\ skins\: :ref:`Array<class_Array>`\[:ref:`GLTFSkin<class_GLTFSkin>`\]\ )                                                                             |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`set_texture_samplers<class_GLTFState_method_set_texture_samplers>`\ (\ texture_samplers\: :ref:`Array<class_Array>`\[:ref:`GLTFTextureSampler<class_GLTFTextureSampler>`\]\ )                        |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`set_textures<class_GLTFState_method_set_textures>`\ (\ textures\: :ref:`Array<class_Array>`\[:ref:`GLTFTexture<class_GLTFTexture>`\]\ )                                                              |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`set_unique_animation_names<class_GLTFState_method_set_unique_animation_names>`\ (\ unique_animation_names\: :ref:`Array<class_Array>`\[:ref:`String<class_String>`\]\ )                              |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                                           | :ref:`set_unique_names<class_GLTFState_method_set_unique_names>`\ (\ unique_names\: :ref:`Array<class_Array>`\[:ref:`String<class_String>`\]\ )                                                            |
+----------------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **HandleBinaryImageMode**: `🔗`




When importing a glTF file with embedded binary images, discards all images and uses untextured materials in their place. Images stored as separate files in the `res://` folder are not affected by this; those will be used as Godot imported them.




When importing a glTF file with embedded binary images, extracts them and saves them to their own files. This allows the image to be imported by Godot's image importer, which can then have their import options customized by the user, including optionally compressing the image to VRAM texture formats.

This will save the images's bytes exactly as-is, without recompression. For image formats supplied by glTF extensions, the file will have a filename ending with the file extension supplied by [GLTFDocumentExtension._get_image_file_extension()](class_gltfdocumentextension.md) of the extension class.

**Note:** This option is editor-only. At runtime, this acts the same as `HANDLE_BINARY_IMAGE_MODE_EMBED_AS_UNCOMPRESSED`.




When importing a glTF file with embedded binary images, embeds textures VRAM compressed with Basis Universal into the generated scene. Images stored as separate files in the `res://` folder are not affected by this; those will be used as Godot imported them.




When importing a glTF file with embedded binary images, embeds textures compressed losslessly into the generated scene. Images stored as separate files in the `res://` folder are not affected by this; those will be used as Godot imported them.


----



## Constants




**HANDLE_BINARY_DISCARD_TEXTURES** = `0` `🔗`

**Deprecated:** Use `HANDLE_BINARY_IMAGE_MODE_DISCARD_TEXTURES` instead.

Discards all embedded textures and uses untextured materials.



**HANDLE_BINARY_EXTRACT_TEXTURES** = `1` `🔗`

**Deprecated:** Use `HANDLE_BINARY_IMAGE_MODE_EXTRACT_TEXTURES` instead.

Extracts embedded textures to be reimported and compressed. Editor only. Acts as uncompressed at runtime.



**HANDLE_BINARY_EMBED_AS_BASISU** = `2` `🔗`

**Deprecated:** Use `HANDLE_BINARY_IMAGE_MODE_EMBED_AS_BASISU` instead.

Embeds textures VRAM compressed with Basis Universal into the generated scene.



**HANDLE_BINARY_EMBED_AS_UNCOMPRESSED** = `3` `🔗`

**Deprecated:** Use `HANDLE_BINARY_IMAGE_MODE_EMBED_AS_UNCOMPRESSED` instead.

Embeds textures compressed losslessly into the generated scene, matching old behavior.


----



## Property Descriptions






- |void| **set_bake_fps**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_bake_fps**\ (\ )

The baking fps of the animation for either import or export.


----





- |void| **set_base_path**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_base_path**\ (\ )

The folder path associated with this glTF data. This is used to find other files the glTF file references, like images or binary buffers. This will be set during import when appending from a file, and will be set during export when writing to a file.


----





- |void| **set_buffers**\ (\ value\: [Array](class_array.md)\[[PackedByteArray](class_packedbytearray.md)\]\ )
- [Array](class_array.md)\[[PackedByteArray](class_packedbytearray.md)\] **get_buffers**\ (\ )


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_copyright**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_copyright**\ (\ )

The copyright string in the asset header of the glTF file. This is set during import if present and export if non-empty. See the glTF asset header documentation for more information.


----





- |void| **set_create_animations**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_create_animations**\ (\ )


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_filename**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_filename**\ (\ )

The file name associated with this glTF data. If it ends with `.gltf`, this is text-based glTF, otherwise this is binary GLB. This will be set during import when appending from a file, and will be set during export when writing to a file. If writing to a buffer, this will be an empty string.


----





- |void| **set_glb_data**\ (\ value\: [PackedByteArray](class_packedbytearray.md)\ )
- [PackedByteArray](class_packedbytearray.md) **get_glb_data**\ (\ )

The binary buffer attached to a .glb file.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedByteArray](class_packedbytearray.md) for more details.


----





- |void| **set_handle_binary_image_mode**\ (\ value\: `HandleBinaryImageMode`\ )
- `HandleBinaryImageMode` **get_handle_binary_image_mode**\ (\ )

When importing a glTF file with unimported raw binary images embedded inside of binary blob buffers, in data URIs, or separate files not imported by Godot, this controls how the images are handled. Images can be discarded, saved as separate files, or embedded in the scene lossily or losslessly. See `HandleBinaryImageMode` for options.

This property does nothing for image files in the `res://` folder imported by Godot, as those are handled by Godot's image importer directly, and then the Godot scene generated from the glTF file will use the images as Godot imported them.


----





- |void| **set_import_as_skeleton_bones**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_import_as_skeleton_bones**\ (\ )

If `true`, forces all GLTFNodes in the document to be bones of a single [Skeleton3D](class_skeleton3d.md) Godot node.


----





- |void| **set_json**\ (\ value\: [Dictionary](class_dictionary.md)\ )
- [Dictionary](class_dictionary.md) **get_json**\ (\ )

The original raw JSON document corresponding to this GLTFState.


----





- |void| **set_major_version**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_major_version**\ (\ )


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_minor_version**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_minor_version**\ (\ )


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_root_nodes**\ (\ value\: [PackedInt32Array](class_packedint32array.md)\ )
- [PackedInt32Array](class_packedint32array.md) **get_root_nodes**\ (\ )

The root nodes of the glTF file. Typically, a glTF file will only have one scene, and therefore one root node. However, a glTF file may have multiple scenes and therefore multiple root nodes, which will be generated as siblings of each other and as children of the root node of the generated Godot scene.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedInt32Array](class_packedint32array.md) for more details.


----





- |void| **set_scene_name**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_scene_name**\ (\ )

The name of the scene. When importing, if not specified, this will be the file name. When exporting, if specified, the scene name will be saved to the glTF file.


----





- |void| **set_use_named_skin_binds**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_use_named_skin_binds**\ (\ )


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----



## Method Descriptions




|void| **add_used_extension**\ (\ extension_name\: [String](class_string.md), required\: [bool](class_bool.md)\ ) `🔗`

Appends an extension to the list of extensions used by this glTF file during serialization. If `required` is `true`, the extension will also be added to the list of required extensions. Do not run this in [GLTFDocumentExtension._export_post()](class_gltfdocumentextension.md), as that stage is too late to add extensions. The final list is sorted alphabetically.


----




Appends the given byte array `data` to the buffers and creates a [GLTFBufferView](class_gltfbufferview.md) for it. The index of the destination [GLTFBufferView](class_gltfbufferview.md) is returned. If `deduplication` is `true`, the buffers are first searched for duplicate data, otherwise new bytes are always appended.


----




Appends the given [GLTFNode](class_gltfnode.md) to the state, and returns its new index. This can be used to export one Godot node as multiple glTF nodes, or inject new glTF nodes at import time. On import, this must be called before [GLTFDocumentExtension._generate_scene_node()](class_gltfdocumentextension.md) finishes for the parent node. On export, this must be called before [GLTFDocumentExtension._export_node()](class_gltfdocumentextension.md) runs for the parent node.

The `godot_scene_node` parameter is the Godot scene node that corresponds to this glTF node. This is highly recommended to be set to a valid node, but may be `null` if there is no corresponding Godot scene node. One Godot scene node may be used for multiple glTF nodes, so if exporting multiple glTF nodes for one Godot scene node, use the same Godot scene node for each.

The `parent_node_index` parameter is the index of the parent [GLTFNode](class_gltfnode.md) in the state. If `-1`, the node will be a root node, otherwise the new node will be added to the parent's list of children. The index will also be written to the [GLTFNode.parent](class_gltfnode.md) property of the new node.


----





	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----




Gets additional arbitrary data in this **GLTFState** instance. This can be used to keep per-file state data in [GLTFDocumentExtension](class_gltfdocumentextension.md) classes, which is important because they are stateless.

The argument should be the [GLTFDocumentExtension](class_gltfdocumentextension.md) name (does not have to match the extension name in the glTF file), and the return value can be anything you set. If nothing was set, the return value is `null`.


----




Returns the [AnimationPlayer](class_animationplayer.md) node with the given index. These nodes are only used during the export process when converting Godot [AnimationPlayer](class_animationplayer.md) nodes to glTF animations.


----




Returns the number of [AnimationPlayer](class_animationplayer.md) nodes in this **GLTFState**. These nodes are only used during the export process when converting Godot [AnimationPlayer](class_animationplayer.md) nodes to glTF animations.


----




Returns an array of all [GLTFAnimation](class_gltfanimation.md)\ s in the glTF file. When importing, these will be generated as animations in an [AnimationPlayer](class_animationplayer.md) node. When exporting, these will be generated from Godot [AnimationPlayer](class_animationplayer.md) nodes.


----





	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----




Returns an array of all [GLTFCamera](class_gltfcamera.md)\ s in the glTF file. These are the cameras that the [GLTFNode.camera](class_gltfnode.md) index refers to.


----




**Deprecated:** Use `handle_binary_image_mode` instead.

Deprecated untyped alias for `handle_binary_image_mode`. When importing a glTF file with unimported raw binary images embedded inside of binary blob buffers, in data URIs, or separate files not imported by Godot, this controls how the images are handled.


----




Gets the images of the glTF file as an array of [Texture2D](class_texture2d.md)\ s. These are the images that the [GLTFTexture.src_image](https://docs.godotengine.org/en/4.7/classes/class_gltftexture.html) index refers to.


----




Returns an array of all [GLTFLight](class_gltflight.md)\ s in the glTF file. These are the lights that the [GLTFNode.light](class_gltfnode.md) index refers to.


----





	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----




Returns an array of all [GLTFMesh](class_gltfmesh.md)\ es in the glTF file. These are the meshes that the [GLTFNode.mesh](class_gltfnode.md) index refers to.


----




Returns the index of the [GLTFNode](class_gltfnode.md) corresponding to this Godot scene node. This is the inverse of `get_scene_node()`. Useful during the export process.

**Note:** Not every Godot scene node will have a corresponding [GLTFNode](class_gltfnode.md), and not every [GLTFNode](class_gltfnode.md) will have a scene node generated. If there is no [GLTFNode](class_gltfnode.md) index for this scene node, `-1` is returned.


----




Returns an array of all [GLTFNode](class_gltfnode.md)\ s in the glTF file. These are the nodes that [GLTFNode.children](class_gltfnode.md) and `root_nodes` refer to. This includes nodes that may not be generated in the Godot scene, or nodes that may generate multiple Godot scene nodes.


----




Returns the Godot scene node that corresponds to the same index as the [GLTFNode](class_gltfnode.md) it was generated from. This is the inverse of `get_node_index()`. Useful during the import process.

**Note:** Not every [GLTFNode](class_gltfnode.md) will have a scene node generated, and not every generated scene node will have a corresponding [GLTFNode](class_gltfnode.md). If there is no scene node for this [GLTFNode](class_gltfnode.md) index, `null` is returned.


----




Returns an array of all [GLTFSkeleton](class_gltfskeleton.md)\ s in the glTF file. These are the skeletons that the [GLTFNode.skeleton](class_gltfnode.md) index refers to.


----




Returns an array of all [GLTFSkin](class_gltfskin.md)\ s in the glTF file. These are the skins that the [GLTFNode.skin](class_gltfnode.md) index refers to.


----




Retrieves the array of texture samplers that are used by the textures contained in the glTF.


----





	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----




Returns an array of unique animation names. This is only used during the import process.


----




Returns an array of unique node names. This is used in both the import process and export process.


----



|void| **set_accessors**\ (\ accessors\: [Array](class_array.md)\[[GLTFAccessor](class_gltfaccessor.md)\]\ ) `🔗`


	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----



|void| **set_additional_data**\ (\ extension_name\: [StringName](class_stringname.md), additional_data\: [Variant](class_variant.md)\ ) `🔗`

Sets additional arbitrary data in this **GLTFState** instance. This can be used to keep per-file state data in [GLTFDocumentExtension](class_gltfdocumentextension.md) classes, which is important because they are stateless.

The first argument should be the [GLTFDocumentExtension](class_gltfdocumentextension.md) name (does not have to match the extension name in the glTF file), and the second argument can be anything you want.


----



|void| **set_animations**\ (\ animations\: [Array](class_array.md)\[[GLTFAnimation](class_gltfanimation.md)\]\ ) `🔗`

Sets the [GLTFAnimation](class_gltfanimation.md)\ s in the state. When importing, these will be generated as animations in an [AnimationPlayer](class_animationplayer.md) node. When exporting, these will be generated from Godot [AnimationPlayer](class_animationplayer.md) nodes.


----



|void| **set_buffer_views**\ (\ buffer_views\: [Array](class_array.md)\[[GLTFBufferView](class_gltfbufferview.md)\]\ ) `🔗`


	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----



|void| **set_cameras**\ (\ cameras\: [Array](class_array.md)\[[GLTFCamera](class_gltfcamera.md)\]\ ) `🔗`

Sets the [GLTFCamera](class_gltfcamera.md)\ s in the state. These are the cameras that the [GLTFNode.camera](class_gltfnode.md) index refers to.


----



|void| **set_handle_binary_image**\ (\ method\: [int](class_int.md)\ ) `🔗`

**Deprecated:** Use `handle_binary_image_mode` instead.

Deprecated untyped alias for `handle_binary_image_mode`. When importing a glTF file with unimported raw binary images embedded inside of binary blob buffers, in data URIs, or separate files not imported by Godot, this controls how the images are handled.


----



|void| **set_images**\ (\ images\: [Array](class_array.md)\[[Texture2D](class_texture2d.md)\]\ ) `🔗`

Sets the images in the state stored as an array of [Texture2D](class_texture2d.md)\ s. This can be used during export. These are the images that the [GLTFTexture.src_image](https://docs.godotengine.org/en/4.7/classes/class_gltftexture.html) index refers to.


----



|void| **set_lights**\ (\ lights\: [Array](class_array.md)\[[GLTFLight](class_gltflight.md)\]\ ) `🔗`

Sets the [GLTFLight](class_gltflight.md)\ s in the state. These are the lights that the [GLTFNode.light](class_gltfnode.md) index refers to.


----



|void| **set_materials**\ (\ materials\: [Array](class_array.md)\[[Material](class_material.md)\]\ ) `🔗`


	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----



|void| **set_meshes**\ (\ meshes\: [Array](class_array.md)\[[GLTFMesh](class_gltfmesh.md)\]\ ) `🔗`

Sets the [GLTFMesh](class_gltfmesh.md)\ es in the state. These are the meshes that the [GLTFNode.mesh](class_gltfnode.md) index refers to.


----



|void| **set_nodes**\ (\ nodes\: [Array](class_array.md)\[[GLTFNode](class_gltfnode.md)\]\ ) `🔗`

Sets the [GLTFNode](class_gltfnode.md)\ s in the state. These are the nodes that [GLTFNode.children](class_gltfnode.md) and `root_nodes` refer to. Some of the nodes set here may not be generated in the Godot scene, or may generate multiple Godot scene nodes.


----



|void| **set_skeletons**\ (\ skeletons\: [Array](class_array.md)\[[GLTFSkeleton](class_gltfskeleton.md)\]\ ) `🔗`

Sets the [GLTFSkeleton](class_gltfskeleton.md)\ s in the state. These are the skeletons that the [GLTFNode.skeleton](class_gltfnode.md) index refers to.


----



|void| **set_skins**\ (\ skins\: [Array](class_array.md)\[[GLTFSkin](class_gltfskin.md)\]\ ) `🔗`

Sets the [GLTFSkin](class_gltfskin.md)\ s in the state. These are the skins that the [GLTFNode.skin](class_gltfnode.md) index refers to.


----



|void| **set_texture_samplers**\ (\ texture_samplers\: [Array](class_array.md)\[[GLTFTextureSampler](https://docs.godotengine.org/en/4.7/classes/class_gltftexturesampler.html)\]\ ) `🔗`

Sets the array of texture samplers that are used by the textures contained in the glTF.


----



|void| **set_textures**\ (\ textures\: [Array](class_array.md)\[[GLTFTexture](https://docs.godotengine.org/en/4.7/classes/class_gltftexture.html)\]\ ) `🔗`


	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----



|void| **set_unique_animation_names**\ (\ unique_animation_names\: [Array](class_array.md)\[[String](class_string.md)\]\ ) `🔗`

Sets the unique animation names in the state. This is only used during the import process.


----



|void| **set_unique_names**\ (\ unique_names\: [Array](class_array.md)\[[String](class_string.md)\]\ ) `🔗`

Sets the unique node names in the state. This is used in both the import process and export process.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [GLTFDocument](class_gltfdocument.md) · [GLTFDocumentExtension](class_gltfdocumentextension.md) · [float](class_float.md) · [String](class_string.md) · [Array](class_array.md) · [PackedByteArray](class_packedbytearray.md) · [bool](class_bool.md) · [Dictionary](class_dictionary.md) · [int](class_int.md) · [PackedInt32Array](class_packedint32array.md) · [GLTFNode](class_gltfnode.md) · [Node](class_node.md) · [GLTFAccessor](class_gltfaccessor.md) · [Variant](class_variant.md) · [StringName](class_stringname.md) · [AnimationPlayer](class_animationplayer.md) · [GLTFAnimation](class_gltfanimation.md) · [GLTFBufferView](class_gltfbufferview.md) · [GLTFCamera](class_gltfcamera.md) · [Texture2D](class_texture2d.md) · [GLTFLight](class_gltflight.md)
