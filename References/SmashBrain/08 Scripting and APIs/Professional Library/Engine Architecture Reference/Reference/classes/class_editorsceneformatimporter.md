---
title: "Godot 4.7 - EditorSceneFormatImporter"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_editorsceneformatimporter.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_editorsceneformatimporter.rst) · [Unmodified local source](../../Source%20Files/classes/class_editorsceneformatimporter.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# EditorSceneFormatImporter


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [EditorSceneFormatImporterBlend](https://docs.godotengine.org/en/4.7/classes/class_editorsceneformatimporterblend.html), [EditorSceneFormatImporterFBX2GLTF](https://docs.godotengine.org/en/4.7/classes/class_editorsceneformatimporterfbx2gltf.html), [EditorSceneFormatImporterGLTF](https://docs.godotengine.org/en/4.7/classes/class_editorsceneformatimportergltf.html), [EditorSceneFormatImporterUFBX](https://docs.godotengine.org/en/4.7/classes/class_editorsceneformatimporterufbx.html)

Imports scenes from third-parties' 3D files.



## Description


**EditorSceneFormatImporter** allows to define an importer script for a third-party 3D format.

To use **EditorSceneFormatImporter**, register it using the [EditorPlugin.add_scene_format_importer_plugin()](class_editorplugin.md) method first.



## Methods




```text
+---------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>` | :ref:`_get_extensions<class_EditorSceneFormatImporter_private_method__get_extensions>`\ (\ ) |virtual| |required| |const|                                                                                                                                                                                                                                                                                          |
+---------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`_get_import_options<class_EditorSceneFormatImporter_private_method__get_import_options>`\ (\ path\: :ref:`String<class_String>`\ ) |virtual|                                                                                                                                                                                                                                                                 |
+---------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>`                     | :ref:`_get_option_visibility<class_EditorSceneFormatImporter_private_method__get_option_visibility>`\ (\ path\: :ref:`String<class_String>`, for_animation\: :ref:`bool<class_bool>`, option\: :ref:`String<class_String>`\ ) |virtual| |const|                                                                                                                                                                    |
+---------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Object<class_Object>`                       | :ref:`_import_scene<class_EditorSceneFormatImporter_private_method__import_scene>`\ (\ path\: :ref:`String<class_String>`, flags\: :ref:`int<class_int>`, options\: :ref:`Dictionary<class_Dictionary>`\ ) |virtual| |required|                                                                                                                                                                                    |
+---------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`add_import_option<class_EditorSceneFormatImporter_method_add_import_option>`\ (\ name\: :ref:`String<class_String>`, value\: :ref:`Variant<class_Variant>`\ )                                                                                                                                                                                                                                                |
+---------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`add_import_option_advanced<class_EditorSceneFormatImporter_method_add_import_option_advanced>`\ (\ type\: :ref:`Variant.Type<enum_@GlobalScope_Variant.Type>`, name\: :ref:`String<class_String>`, default_value\: :ref:`Variant<class_Variant>`, hint\: :ref:`PropertyHint<enum_@GlobalScope_PropertyHint>` = 0, hint_string\: :ref:`String<class_String>` = "", usage_flags\: :ref:`int<class_int>` = 6\ ) |
+---------------------------------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




flags **ImportFlags**: `🔗`




Unused flag (this has no effect when enabled).




Import animations from the 3D scene. When importing a scene as an [AnimationLibrary](class_animationlibrary.md), this flag is always enabled.




Unused flag (this has no effect when enabled).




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



## Method Descriptions





Return supported file extensions for this scene importer.


----



|void| **_get_import_options**\ (\ path\: [String](class_string.md)\ ) |virtual| `🔗`

Override to add general import options. These will appear in the main import dock on the editor. Add options via `add_import_option()` and `add_import_option_advanced()`.

**Note:** All **EditorSceneFormatImporter** and [EditorScenePostImportPlugin](class_editorscenepostimportplugin.md) instances will add options for all files. It is good practice to check the file extension when `path` is non-empty.

When the user is editing project settings, `path` will be empty. It is recommended to add all options when `path` is empty to allow the user to customize Import Defaults.


----




Should return `true` to show the given option, `false` to hide the given option, or `null` to ignore.


----




Perform the bulk of the scene import logic here, for example using [GLTFDocument](class_gltfdocument.md) or [FBXDocument](https://docs.godotengine.org/en/4.7/classes/class_fbxdocument.html).


----



|void| **add_import_option**\ (\ name\: [String](class_string.md), value\: [Variant](class_variant.md)\ ) `🔗`

Add a specific import option (name and default value only). This function can only be called from `_get_import_options()`.


----



|void| **add_import_option_advanced**\ (\ type\: [Variant.Type](class_@globalscope.md), name\: [String](class_string.md), default_value\: [Variant](class_variant.md), hint\: [PropertyHint](class_@globalscope.md) = 0, hint_string\: [String](class_string.md) = "", usage_flags\: [int](class_int.md) = 6\ ) `🔗`

Add a specific import option. This function can only be called from `_get_import_options()`.

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [EditorPlugin](class_editorplugin.md) · [PackedStringArray](class_packedstringarray.md) · [String](class_string.md) · [Variant](class_variant.md) · [bool](class_bool.md) · [int](class_int.md) · [Dictionary](class_dictionary.md) · [@GlobalScope](class_@globalscope.md) · [AnimationLibrary](class_animationlibrary.md) · [Skin](class_skin.md) · [MeshInstance3D](class_meshinstance3d.md) · [NodePath](class_nodepath.md) · [Skeleton3D](class_skeleton3d.md) · [EditorScenePostImportPlugin](class_editorscenepostimportplugin.md) · [GLTFDocument](class_gltfdocument.md)
