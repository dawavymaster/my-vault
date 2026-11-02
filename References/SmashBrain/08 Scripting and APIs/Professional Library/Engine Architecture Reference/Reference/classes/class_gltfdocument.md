---
title: "Godot 4.7 - GLTFDocument"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gltfdocument.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gltfdocument.rst) · [Unmodified local source](../../Source%20Files/classes/class_gltfdocument.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GLTFDocument


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [FBXDocument](https://docs.godotengine.org/en/4.7/classes/class_fbxdocument.html)

Class for importing and exporting glTF files in and out of Godot.



## Description


GLTFDocument supports reading data from a glTF file, buffer, or Godot scene. This data can then be written to the filesystem, buffer, or used to create a Godot scene.

All of the data in a glTF scene is stored in the [GLTFState](class_gltfstate.md) class. GLTFDocument processes state objects, but does not contain any scene data itself. GLTFDocument has member variables to store export configuration settings such as the image format, but is otherwise stateless. Multiple scenes can be processed with the same settings using the same GLTFDocument object and different [GLTFState](class_gltfstate.md) objects.

GLTFDocument can be extended with arbitrary functionality by extending the [GLTFDocumentExtension](class_gltfdocumentextension.md) class and registering it with GLTFDocument via `register_gltf_document_extension()`. This allows for custom data to be imported and exported.



## Tutorials


- [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)

- [glTF 'What the duck?' guide](https://www.khronos.org/files/gltf20-reference-guide.pdf)

- [Khronos glTF specification](https://registry.khronos.org/glTF/)



## Properties




```text
+---------------------------------------------------------+-----------------------------------------------------------------------------------+------------+
| :ref:`String<class_String>`                             | :ref:`fallback_image_format<class_GLTFDocument_property_fallback_image_format>`   | ``"None"`` |
+---------------------------------------------------------+-----------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>`                               | :ref:`fallback_image_quality<class_GLTFDocument_property_fallback_image_quality>` | ``0.25``   |
+---------------------------------------------------------+-----------------------------------------------------------------------------------+------------+
| :ref:`String<class_String>`                             | :ref:`image_format<class_GLTFDocument_property_image_format>`                     | ``"PNG"``  |
+---------------------------------------------------------+-----------------------------------------------------------------------------------+------------+
| :ref:`float<class_float>`                               | :ref:`lossy_quality<class_GLTFDocument_property_lossy_quality>`                   | ``0.75``   |
+---------------------------------------------------------+-----------------------------------------------------------------------------------+------------+
| :ref:`RootNodeMode<enum_GLTFDocument_RootNodeMode>`     | :ref:`root_node_mode<class_GLTFDocument_property_root_node_mode>`                 | ``0``      |
+---------------------------------------------------------+-----------------------------------------------------------------------------------+------------+
| :ref:`TextureMapMode<enum_GLTFDocument_TextureMapMode>` | :ref:`texture_map_mode<class_GLTFDocument_property_texture_map_mode>`             | ``1``      |
+---------------------------------------------------------+-----------------------------------------------------------------------------------+------------+
| :ref:`VisibilityMode<enum_GLTFDocument_VisibilityMode>` | :ref:`visibility_mode<class_GLTFDocument_property_visibility_mode>`               | ``0``      |
+---------------------------------------------------------+-----------------------------------------------------------------------------------+------------+
```




## Methods




```text
+---------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`                         | :ref:`append_from_buffer<class_GLTFDocument_method_append_from_buffer>`\ (\ bytes\: :ref:`PackedByteArray<class_PackedByteArray>`, base_path\: :ref:`String<class_String>`, state\: :ref:`GLTFState<class_GLTFState>`, flags\: :ref:`int<class_int>` = 0\ )                       |
+---------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`                         | :ref:`append_from_file<class_GLTFDocument_method_append_from_file>`\ (\ path\: :ref:`String<class_String>`, state\: :ref:`GLTFState<class_GLTFState>`, flags\: :ref:`int<class_int>` = 0, base_path\: :ref:`String<class_String>` = ""\ )                                         |
+---------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`                         | :ref:`append_from_scene<class_GLTFDocument_method_append_from_scene>`\ (\ node\: :ref:`Node<class_Node>`, state\: :ref:`GLTFState<class_GLTFState>`, flags\: :ref:`int<class_int>` = 0\ )                                                                                         |
+---------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`GLTFObjectModelProperty<class_GLTFObjectModelProperty>` | :ref:`export_object_model_property<class_GLTFDocument_method_export_object_model_property>`\ (\ state\: :ref:`GLTFState<class_GLTFState>`, node_path\: :ref:`NodePath<class_NodePath>`, godot_node\: :ref:`Node<class_Node>`, gltf_node_index\: :ref:`int<class_int>`\ ) |static| |
+---------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedByteArray<class_PackedByteArray>`                 | :ref:`generate_buffer<class_GLTFDocument_method_generate_buffer>`\ (\ state\: :ref:`GLTFState<class_GLTFState>`\ )                                                                                                                                                                |
+---------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Node<class_Node>`                                       | :ref:`generate_scene<class_GLTFDocument_method_generate_scene>`\ (\ state\: :ref:`GLTFState<class_GLTFState>`, bake_fps\: :ref:`float<class_float>` = 30, trimming\: :ref:`bool<class_bool>` = false, remove_immutable_tracks\: :ref:`bool<class_bool>` = true\ )                 |
+---------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>`             | :ref:`get_supported_gltf_extensions<class_GLTFDocument_method_get_supported_gltf_extensions>`\ (\ ) |static|                                                                                                                                                                      |
+---------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`GLTFObjectModelProperty<class_GLTFObjectModelProperty>` | :ref:`import_object_model_property<class_GLTFDocument_method_import_object_model_property>`\ (\ state\: :ref:`GLTFState<class_GLTFState>`, json_pointer\: :ref:`String<class_String>`\ ) |static|                                                                                 |
+---------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                        | :ref:`register_gltf_document_extension<class_GLTFDocument_method_register_gltf_document_extension>`\ (\ extension\: :ref:`GLTFDocumentExtension<class_GLTFDocumentExtension>`, first_priority\: :ref:`bool<class_bool>` = false\ ) |static|                                       |
+---------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                        | :ref:`unregister_gltf_document_extension<class_GLTFDocument_method_unregister_gltf_document_extension>`\ (\ extension\: :ref:`GLTFDocumentExtension<class_GLTFDocumentExtension>`\ ) |static|                                                                                     |
+---------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`                         | :ref:`write_to_filesystem<class_GLTFDocument_method_write_to_filesystem>`\ (\ state\: :ref:`GLTFState<class_GLTFState>`, path\: :ref:`String<class_String>`\ )                                                                                                                    |
+---------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **RootNodeMode**: `🔗`




Treat the Godot scene's root node as the root node of the glTF file, and mark it as the single root node via the `GODOT_single_root` glTF extension. This will be parsed the same as `ROOT_NODE_MODE_KEEP_ROOT` if the implementation does not support `GODOT_single_root`.




Treat the Godot scene's root node as the root node of the glTF file, but do not mark it as anything special. An extra root node will be generated when importing into Godot. This uses only vanilla glTF features. This is equivalent to the behavior in Godot 4.1 and earlier.




Treat the Godot scene's root node as the name of the glTF scene, and add all of its children as root nodes of the glTF file. This uses only vanilla glTF features. This avoids an extra root node, but only the name of the Godot scene's root node will be preserved, as it will not be saved as a node.


----



enum **TextureMapMode**: `🔗`




Import the texture maps in the glTF file as they are, without trying to fit them into specific texture slots suitable for Godot's built-in materials. This may be desirable if using the glTF file with custom shaders, but may not display correctly with Godot's built-in materials. This is equivalent to the behavior in Godot 4.6 and earlier.




Import the texture maps in the glTF file remapped to the most suitable texture slots based on Godot's [StandardMaterial3D](https://docs.godotengine.org/en/4.7/classes/class_standardmaterial3d.html) class. This is the default behavior.


----



enum **VisibilityMode**: `🔗`




If the scene contains any non-visible nodes, include them, mark them as non-visible with `KHR_node_visibility`, and require that importers respect their non-visibility. Downside: If the importer does not support `KHR_node_visibility`, the file cannot be imported.




If the scene contains any non-visible nodes, include them, mark them as non-visible with `KHR_node_visibility`, and do not impose any requirements on importers. Downside: If the importer does not support `KHR_node_visibility`, invisible objects will be visible.




If the scene contains any non-visible nodes, do not include them in the export. This is the same as the behavior in Godot 4.4 and earlier. Downside: Invisible nodes will not exist in the exported file.


----



flags **ImportFlags**: `🔗`




If `true`, generate vertex tangents using [Mikktspace](http://www.mikktspace.com/) if the input meshes don't have tangent data. When possible, it's recommended to let the 3D modeling software generate tangents on export instead of relying on this option. Tangents are required for correct display of normal and height maps, along with any material/shader features that require tangents.

If you don't need material features that require tangents, disabling this can reduce output file size and speed up importing if the source 3D file doesn't contain tangents.




If checked, use named [Skin](class_skin.md)\ s for animation. The [MeshInstance3D](class_meshinstance3d.md) node contains 3 properties of relevance here: a skeleton [NodePath](class_nodepath.md) pointing to the [Skeleton3D](class_skeleton3d.md) node (usually `..`), a mesh, and a skin:

- The [Skeleton3D](class_skeleton3d.md) node contains a list of bones with names, their pose and rest, a name, and a parent bone.

- The mesh is all of the raw vertex data needed to display a mesh. In terms of the mesh, it knows how vertices are weight-painted and uses some internal numbering often imported from 3D modeling software.

- The skin contains the information necessary to bind this mesh onto this Skeleton3D. For each of the internal bone IDs chosen by the 3D modeling software, it contains two things. Firstly, a matrix known as the Bind Pose Matrix, Inverse Bind Matrix, or IBM for short. Secondly, the [Skin](class_skin.md) contains each bone's name (if this flag is enabled), or the bone's index within the [Skeleton3D](class_skeleton3d.md) list (if this flag is disabled).

Together, this information is enough to tell Godot how to use the bone poses in the [Skeleton3D](class_skeleton3d.md) node to render the mesh from each [MeshInstance3D](class_meshinstance3d.md). Note that each [MeshInstance3D](class_meshinstance3d.md) may share binds, as is common in models exported from Blender, or each [MeshInstance3D](class_meshinstance3d.md) may use a separate [Skin](class_skin.md) object, as is common in models exported from other tools such as Maya.




Ignore meshes and materials on import. When importing a scene as an [AnimationLibrary](class_animationlibrary.md), this flag is always enabled.




If `true`, mesh compression will not be used. Consider enabling if you notice blocky artifacts in your mesh normals or UVs, or if you have meshes that are larger than a few thousand meters in each direction.


----



## Property Descriptions






- |void| **set_fallback_image_format**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_fallback_image_format**\ (\ )

The user-friendly name of the fallback image format. This is used when exporting the glTF file, including writing to a file and writing to a byte array.

This property may only be one of "None", "PNG", or "JPEG", and is only used when the `image_format` is not one of "None", "PNG", or "JPEG". If having multiple extension image formats is desired, that can be done using a [GLTFDocumentExtension](class_gltfdocumentextension.md) class - this property only covers the use case of providing a base glTF fallback image when using a custom image format.


----





- |void| **set_fallback_image_quality**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_fallback_image_quality**\ (\ )

The quality of the fallback image, if any. For PNG files, this downscales the image on both dimensions by this factor. For JPEG files, this is the lossy quality of the image. A low value is recommended, since including multiple high quality images in a glTF file defeats the file size gains of using a more efficient image format.


----





- |void| **set_image_format**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_image_format**\ (\ )

The user-friendly name of the export image format. This is used when exporting the glTF file, including writing to a file and writing to a byte array.

By default, Godot allows the following options: "None", "PNG", "JPEG", "Lossless WebP", and "Lossy WebP". Support for more image formats can be added in [GLTFDocumentExtension](class_gltfdocumentextension.md) classes. A single extension class can provide multiple options for the specific format to use, or even an option that uses multiple formats at once.


----





- |void| **set_lossy_quality**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_lossy_quality**\ (\ )

If `image_format` is a lossy image format, this determines the lossy quality of the image. On a range of `0.0` to `1.0`, where `0.0` is the lowest quality and `1.0` is the highest quality. A lossy quality of `1.0` is not the same as lossless.


----





- |void| **set_root_node_mode**\ (\ value\: `RootNodeMode`\ )
- `RootNodeMode` **get_root_node_mode**\ (\ )

How to process the root node during export. The default and recommended value is `ROOT_NODE_MODE_SINGLE_ROOT`.

**Note:** Regardless of how the glTF file is exported, when importing, the root node type and name can be overridden in the scene import settings tab.


----





- |void| **set_texture_map_mode**\ (\ value\: `TextureMapMode`\ )
- `TextureMapMode` **get_texture_map_mode**\ (\ )

How to handle texture maps during import. The default and recommended value is `TEXTURE_MAP_MODE_REMAP_TO_STANDARD_MATERIAL`, which automatically remaps from glTF's flexible texture map system to the more specific texture map slots in Godot's [StandardMaterial3D](https://docs.godotengine.org/en/4.7/classes/class_standardmaterial3d.html) class. Alternatively, `TEXTURE_MAP_MODE_DO_NOT_REMAP` can be used to preserve the original texture maps from the glTF file, which may be desirable if using the glTF file with custom shaders, but may not display correctly with Godot's built-in materials.


----





- |void| **set_visibility_mode**\ (\ value\: `VisibilityMode`\ )
- `VisibilityMode` **get_visibility_mode**\ (\ )

How to deal with node visibility during export. This setting does nothing if all nodes are visible. The default and recommended value is `VISIBILITY_MODE_INCLUDE_REQUIRED`, which uses the `KHR_node_visibility` extension.


----



## Method Descriptions





Takes a [PackedByteArray](class_packedbytearray.md) defining a glTF and imports the data to the given [GLTFState](class_gltfstate.md) object through the `state` parameter.

**Note:** The `base_path` tells `append_from_buffer()` where to find dependencies and can be empty.


----




Takes a path to a glTF file and imports the data at that file path to the given [GLTFState](class_gltfstate.md) object through the `state` parameter.

**Note:** The `base_path` tells `append_from_file()` where to find dependencies and can be empty.


----




Takes a Godot Engine scene node and exports it and its descendants to the given [GLTFState](class_gltfstate.md) object through the `state` parameter.


----




Determines a mapping between the given Godot `node_path` and the corresponding glTF Object Model JSON pointer(s) in the generated glTF file. The details of this mapping are returned in a [GLTFObjectModelProperty](class_gltfobjectmodelproperty.md) object. Additional mappings can be supplied via the [GLTFDocumentExtension._import_object_model_property()](class_gltfdocumentextension.md) callback method.


----




Takes a [GLTFState](class_gltfstate.md) object through the `state` parameter and returns a glTF [PackedByteArray](class_packedbytearray.md).


----




Takes a [GLTFState](class_gltfstate.md) object through the `state` parameter and returns a Godot Engine scene node.

The `bake_fps` parameter overrides the bake_fps in `state`.


----




Returns a list of all support glTF extensions, including extensions supported directly by the engine, and extensions supported by user plugins registering [GLTFDocumentExtension](class_gltfdocumentextension.md) classes.

**Note:** If this method is run before a GLTFDocumentExtension is registered, its extensions won't be included in the list. Be sure to only run this method after all extensions are registered. If you run this when the engine starts, consider waiting a frame before calling this method to ensure all extensions are registered.


----




Determines a mapping between the given glTF Object Model `json_pointer` and the corresponding Godot node path(s) in the generated Godot scene. The details of this mapping are returned in a [GLTFObjectModelProperty](class_gltfobjectmodelproperty.md) object. Additional mappings can be supplied via the [GLTFDocumentExtension._export_object_model_property()](class_gltfdocumentextension.md) callback method.


----



|void| **register_gltf_document_extension**\ (\ extension\: [GLTFDocumentExtension](class_gltfdocumentextension.md), first_priority\: [bool](class_bool.md) = false\ ) |static| `🔗`

Registers the given [GLTFDocumentExtension](class_gltfdocumentextension.md) instance with GLTFDocument. If `first_priority` is `true`, this extension will be run first. Otherwise, it will be run last.

**Note:** Like GLTFDocument itself, all GLTFDocumentExtension classes must be stateless in order to function properly. If you need to store data, use the `set_additional_data` and `get_additional_data` methods in [GLTFState](class_gltfstate.md) or [GLTFNode](class_gltfnode.md).


----



|void| **unregister_gltf_document_extension**\ (\ extension\: [GLTFDocumentExtension](class_gltfdocumentextension.md)\ ) |static| `🔗`

Unregisters the given [GLTFDocumentExtension](class_gltfdocumentextension.md) instance.


----




Takes a [GLTFState](class_gltfstate.md) object through the `state` parameter and writes a glTF file to the filesystem.

**Note:** The extension of the glTF file determines if it is a .glb binary file or a .gltf text file.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [GLTFState](class_gltfstate.md) · [GLTFDocumentExtension](class_gltfdocumentextension.md) · [String](class_string.md) · [float](class_float.md) · [@GlobalScope](class_@globalscope.md) · [PackedByteArray](class_packedbytearray.md) · [int](class_int.md) · [Node](class_node.md) · [GLTFObjectModelProperty](class_gltfobjectmodelproperty.md) · [NodePath](class_nodepath.md) · [bool](class_bool.md) · [PackedStringArray](class_packedstringarray.md) · [Skin](class_skin.md) · [MeshInstance3D](class_meshinstance3d.md) · [Skeleton3D](class_skeleton3d.md) · [AnimationLibrary](class_animationlibrary.md) · [GLTFNode](class_gltfnode.md) · [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)
