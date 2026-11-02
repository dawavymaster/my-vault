---
title: "Godot 4.7 - Resource"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_resource.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_resource.rst) · [Unmodified local source](../../Source%20Files/classes/class_resource.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Resource


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [Animation](class_animation.md), [AnimationLibrary](class_animationlibrary.md), [AnimationNode](class_animationnode.md), [AnimationNodeStateMachinePlayback](class_animationnodestatemachineplayback.md), [AnimationNodeStateMachineTransition](class_animationnodestatemachinetransition.md), [AudioBusLayout](https://docs.godotengine.org/en/4.7/classes/class_audiobuslayout.html), [AudioEffect](class_audioeffect.md), [AudioStream](class_audiostream.md), [BitMap](class_bitmap.md), [BoneMap](class_bonemap.md), [ButtonGroup](https://docs.godotengine.org/en/4.7/classes/class_buttongroup.html), [CameraAttributes](class_cameraattributes.md), [ColorPalette](https://docs.godotengine.org/en/4.7/classes/class_colorpalette.html), [Compositor](https://docs.godotengine.org/en/4.7/classes/class_compositor.html), [CompositorEffect](class_compositoreffect.md), [CryptoKey](class_cryptokey.md), [Curve](class_curve.md), [Curve2D](class_curve2d.md), [Curve3D](class_curve3d.md), [EditorNode3DGizmoPlugin](class_editornode3dgizmoplugin.md), [EditorSettings](class_editorsettings.md), [Environment](class_environment.md), [FoldableGroup](https://docs.godotengine.org/en/4.7/classes/class_foldablegroup.html), [Font](class_font.md), [GDExtension](class_gdextension.md), [GLTFAccessor](class_gltfaccessor.md), [GLTFAnimation](class_gltfanimation.md), [GLTFBufferView](class_gltfbufferview.md), [GLTFCamera](class_gltfcamera.md), [GLTFDocument](class_gltfdocument.md), [GLTFDocumentExtension](class_gltfdocumentextension.md), [GLTFLight](class_gltflight.md), [GLTFMesh](class_gltfmesh.md), [GLTFNode](class_gltfnode.md), [GLTFPhysicsBody](class_gltfphysicsbody.md), [GLTFPhysicsShape](class_gltfphysicsshape.md), [GLTFSkeleton](class_gltfskeleton.md), [GLTFSkin](class_gltfskin.md), [GLTFSpecGloss](https://docs.godotengine.org/en/4.7/classes/class_gltfspecgloss.html), [GLTFState](class_gltfstate.md), [GLTFTexture](https://docs.godotengine.org/en/4.7/classes/class_gltftexture.html), [GLTFTextureSampler](https://docs.godotengine.org/en/4.7/classes/class_gltftexturesampler.html), [Gradient](class_gradient.md), [Image](class_image.md), [ImporterMesh](class_importermesh.md), [InputEvent](class_inputevent.md), [JointLimitation3D](https://docs.godotengine.org/en/4.7/classes/class_jointlimitation3d.html), [JSON](class_json.md), [LabelSettings](class_labelsettings.md), [LightmapGIData](class_lightmapgidata.md), [Material](class_material.md), [Mesh](class_mesh.md), [MeshLibrary](class_meshlibrary.md), [MissingResource](https://docs.godotengine.org/en/4.7/classes/class_missingresource.html), [MultiMesh](class_multimesh.md), [NavigationMesh](class_navigationmesh.md), [NavigationMeshSourceGeometryData2D](class_navigationmeshsourcegeometrydata2d.md), [NavigationMeshSourceGeometryData3D](class_navigationmeshsourcegeometrydata3d.md), [NavigationPolygon](class_navigationpolygon.md), [Noise](class_noise.md), [Occluder3D](https://docs.godotengine.org/en/4.7/classes/class_occluder3d.html), [OccluderPolygon2D](https://docs.godotengine.org/en/4.7/classes/class_occluderpolygon2d.html), [OggPacketSequence](https://docs.godotengine.org/en/4.7/classes/class_oggpacketsequence.html), [OpenXRAction](class_openxraction.md), [OpenXRActionMap](class_openxractionmap.md), [OpenXRActionSet](class_openxractionset.md), [OpenXRBindingModifier](https://docs.godotengine.org/en/4.7/classes/class_openxrbindingmodifier.html), [OpenXRHapticBase](https://docs.godotengine.org/en/4.7/classes/class_openxrhapticbase.html), [OpenXRInteractionProfile](https://docs.godotengine.org/en/4.7/classes/class_openxrinteractionprofile.html), [OpenXRIPBinding](class_openxripbinding.md), [PackedDataContainer](class_packeddatacontainer.md), [PackedScene](class_packedscene.md), [PhysicsMaterial](class_physicsmaterial.md), [PolygonPathFinder](class_polygonpathfinder.md), [RDShaderFile](https://docs.godotengine.org/en/4.7/classes/class_rdshaderfile.html), [RDShaderSPIRV](class_rdshaderspirv.md), [RichTextEffect](https://docs.godotengine.org/en/4.7/classes/class_richtexteffect.html), [SceneReplicationConfig](class_scenereplicationconfig.md), [Script](class_script.md), [Shader](class_shader.md), [ShaderInclude](https://docs.godotengine.org/en/4.7/classes/class_shaderinclude.html), [Shape2D](class_shape2d.md), [Shape3D](class_shape3d.md), [Shortcut](class_shortcut.md), [SkeletonModification2D](class_skeletonmodification2d.md), [SkeletonModificationStack2D](class_skeletonmodificationstack2d.md), [SkeletonProfile](class_skeletonprofile.md), [Skin](class_skin.md), [Sky](class_sky.md), [SpriteFrames](class_spriteframes.md), [StyleBox](class_stylebox.md), [SyntaxHighlighter](class_syntaxhighlighter.md), [Texture](https://docs.godotengine.org/en/4.7/classes/class_texture.html), [Theme](class_theme.md), [TileMapPattern](https://docs.godotengine.org/en/4.7/classes/class_tilemappattern.html), [TileSet](class_tileset.md), [TileSetSource](class_tilesetsource.md), [Translation](class_translation.md), [VideoStream](https://docs.godotengine.org/en/4.7/classes/class_videostream.html), [VideoStreamPlayback](class_videostreamplayback.md), [VisualShaderNode](class_visualshadernode.md), [VoxelGIData](class_voxelgidata.md), [World2D](https://docs.godotengine.org/en/4.7/classes/class_world2d.html), [World3D](https://docs.godotengine.org/en/4.7/classes/class_world3d.html), [X509Certificate](https://docs.godotengine.org/en/4.7/classes/class_x509certificate.html)

Base class for serializable objects.



## Description


Resource is the base class for all Godot-specific resource types, serving primarily as data containers. Since they inherit from [RefCounted](class_refcounted.md), resources are reference-counted and freed when no longer in use. They can also be nested within other resources, and saved on disk. [PackedScene](class_packedscene.md), one of the most common [Object](class_object.md)\ s in a Godot project, is also a resource, uniquely capable of storing and instantiating the [Node](class_node.md)\ s it contains as many times as desired.

In GDScript, resources can loaded from disk by their `resource_path` using [@GDScript.load()](class_@gdscript.md) or [@GDScript.preload()](class_@gdscript.md).

The engine keeps a global cache of all loaded resources, referenced by paths (see [ResourceLoader.has_cached()](class_resourceloader.md)). A resource will be cached when loaded for the first time and removed from cache once all references are released. When a resource is cached, subsequent loads using its path will return the cached reference.

**Note:** In C#, resources will not be freed instantly after they are no longer in use. Instead, garbage collection will run periodically and will free resources that are no longer in use. This means that unused resources will remain in memory for a while before being removed.



## Tutorials


- [Resources](../tutorials/scripting/resources.md)

- [When and how to avoid using nodes for everything](../tutorials/best_practices/node_alternatives.md)



## Properties




```text
+-----------------------------+-----------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`     | :ref:`resource_local_to_scene<class_Resource_property_resource_local_to_scene>`   | ``false`` |
+-----------------------------+-----------------------------------------------------------------------------------+-----------+
| :ref:`String<class_String>` | :ref:`resource_name<class_Resource_property_resource_name>`                       | ``""``    |
+-----------------------------+-----------------------------------------------------------------------------------+-----------+
| :ref:`String<class_String>` | :ref:`resource_path<class_Resource_property_resource_path>`                       | ``""``    |
+-----------------------------+-----------------------------------------------------------------------------------+-----------+
| :ref:`String<class_String>` | :ref:`resource_scene_unique_id<class_Resource_property_resource_scene_unique_id>` |           |
+-----------------------------+-----------------------------------------------------------------------------------+-----------+
```




## Methods




```text
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`                 | :ref:`_get_rid<class_Resource_private_method__get_rid>`\ (\ ) |virtual| |const|                                                                                   |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`_reset_state<class_Resource_private_method__reset_state>`\ (\ ) |virtual|                                                                                   |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`_set_path_cache<class_Resource_private_method__set_path_cache>`\ (\ path\: :ref:`String<class_String>`\ ) |virtual| |const|                                 |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`_setup_local_to_scene<class_Resource_private_method__setup_local_to_scene>`\ (\ ) |virtual|                                                                 |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`copy_from_resource<class_Resource_method_copy_from_resource>`\ (\ resource\: :ref:`Resource<class_Resource>`\ )                                             |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Resource<class_Resource>`       | :ref:`duplicate<class_Resource_method_duplicate>`\ (\ deep\: :ref:`bool<class_bool>` = false\ ) |const|                                                           |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Resource<class_Resource>`       | :ref:`duplicate_deep<class_Resource_method_duplicate_deep>`\ (\ deep_subresources_mode\: :ref:`DeepDuplicateMode<enum_Resource_DeepDuplicateMode>` = 1\ ) |const| |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`emit_changed<class_Resource_method_emit_changed>`\ (\ )                                                                                                     |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`           | :ref:`generate_scene_unique_id<class_Resource_method_generate_scene_unique_id>`\ (\ ) |static|                                                                    |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`           | :ref:`get_id_for_path<class_Resource_method_get_id_for_path>`\ (\ path\: :ref:`String<class_String>`\ ) |const|                                                   |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Node<class_Node>`               | :ref:`get_local_scene<class_Resource_method_get_local_scene>`\ (\ ) |const|                                                                                       |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`                 | :ref:`get_rid<class_Resource_method_get_rid>`\ (\ ) |const|                                                                                                       |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`               | :ref:`is_built_in<class_Resource_method_is_built_in>`\ (\ ) |const|                                                                                               |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`reset_state<class_Resource_method_reset_state>`\ (\ )                                                                                                       |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`set_id_for_path<class_Resource_method_set_id_for_path>`\ (\ path\: :ref:`String<class_String>`, id\: :ref:`String<class_String>`\ )                         |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`set_path_cache<class_Resource_method_set_path_cache>`\ (\ path\: :ref:`String<class_String>`\ )                                                             |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`setup_local_to_scene<class_Resource_method_setup_local_to_scene>`\ (\ )                                                                                     |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                | :ref:`take_over_path<class_Resource_method_take_over_path>`\ (\ path\: :ref:`String<class_String>`\ )                                                             |
+---------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**changed**\ (\ ) `🔗`

Emitted when the resource changes, usually when one of its properties is modified. See also `emit_changed()`.

**Note:** This signal is not emitted automatically for properties of custom resources. If necessary, a setter needs to be created to emit the signal.


----



**setup_local_to_scene_requested**\ (\ ) `🔗`

**Deprecated:** This signal is only emitted when the resource is created. Override `_setup_local_to_scene()` instead.

Emitted by a newly duplicated resource with `resource_local_to_scene` set to `true`.


----



## Enumerations




enum **DeepDuplicateMode**: `🔗`




No subresources at all are duplicated. This is useful even in a deep duplication to have all the arrays and dictionaries duplicated but still pointing to the original resources.




Only subresources without a path or with a scene-local path will be duplicated.




Every subresource found will be duplicated, even if it has a non-local path. In other words, even potentially big resources stored separately will be duplicated.


----



## Property Descriptions






- |void| **set_local_to_scene**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_local_to_scene**\ (\ )

If `true`, the resource is duplicated for each instance of all scenes using it. At run-time, the resource can be modified in one scene without affecting other instances (see [PackedScene.instantiate()](class_packedscene.md)).

**Note:** Changing this property at run-time has no effect on already created duplicate resources.


----





- |void| **set_name**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_name**\ (\ )

An optional name for this resource. When defined, its value is displayed to represent the resource in the Inspector dock. For built-in scripts, the name is displayed as part of the tab name in the script editor.

**Note:** Some resource formats do not support resource names. You can still set the name in the editor or via code, but it will be lost when the resource is reloaded. For example, only built-in scripts can have a resource name, while scripts stored in separate files cannot.


----





- |void| **set_path**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_path**\ (\ )

The unique path to this resource. If it has been saved to disk, the value will be its filepath. If the resource is exclusively contained within a scene, the value will be the [PackedScene](class_packedscene.md)'s filepath, followed by a unique identifier.

**Note:** Setting this property manually may fail if a resource with the same path has already been previously loaded. If necessary, use `take_over_path()`.


----





- |void| **set_scene_unique_id**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_scene_unique_id**\ (\ )

A unique identifier relative to this resource's scene. If left empty, the ID is automatically generated when this resource is saved inside a [PackedScene](class_packedscene.md). If the resource is not inside a scene, this property is empty by default.

**Note:** When the [PackedScene](class_packedscene.md) is saved, if multiple resources in the same scene use the same ID, only the earliest resource in the scene hierarchy keeps the original ID. The other resources are assigned new IDs from `generate_scene_unique_id()`.

**Note:** Setting this property does not emit the `changed` signal.

**Warning:** When setting, the ID must only consist of letters, numbers, and underscores. Otherwise, it will fail and default to a randomly generated ID.


----



## Method Descriptions





Override this method to return a custom [RID](class_rid.md) when `get_rid()` is called.


----



|void| **_reset_state**\ (\ ) |virtual| `🔗`

For resources that store state in non-exported properties, such as via [Object._validate_property()](class_object.md) or [Object._get_property_list()](class_object.md), this method must be implemented to clear them.


----



|void| **_set_path_cache**\ (\ path\: [String](class_string.md)\ ) |virtual| |const| `🔗`

Override this method to execute additional logic after `set_path_cache()` is called on this object.


----



|void| **_setup_local_to_scene**\ (\ ) |virtual| `🔗`

Override this method to customize the newly duplicated resource created from [PackedScene.instantiate()](class_packedscene.md), if the original's `resource_local_to_scene` is set to `true`.

**Example:** Set a random `damage` value to every local resource from an instantiated scene:


```text
extends Resource

var damage = 0

func _setup_local_to_scene():
    damage = randi_range(10, 40)
```


----




Copies the data from `resource` into this resource. Both resources must share the same class.


----




Duplicates this resource, returning a new resource with its `export`\ ed or [@GlobalScope.PROPERTY_USAGE_STORAGE](class_@globalscope.md) properties copied from the original.

If `deep` is `false`, a **shallow** copy is returned: nested [Array](class_array.md), [Dictionary](class_dictionary.md), and **Resource** properties are not duplicated and are shared with the original resource.

If `deep` is `true`, a **deep** copy is returned: all nested arrays, dictionaries, and packed arrays are also duplicated (recursively). Any **Resource** found inside will only be duplicated if it's local, like `DEEP_DUPLICATE_INTERNAL` used with `duplicate_deep()`.

The following exceptions apply:

- Subresource properties with the [@GlobalScope.PROPERTY_USAGE_ALWAYS_DUPLICATE](class_@globalscope.md) flag are always duplicated (recursively or not, depending on `deep`).

- Subresource properties with the [@GlobalScope.PROPERTY_USAGE_NEVER_DUPLICATE](class_@globalscope.md) flag are never duplicated.

**Note:** For custom resources, this method will fail if [Object._init()](class_object.md) has been defined with required parameters.

**Note:** When duplicating with `deep` set to `true`, each resource found, including the one on which this method is called, will be only duplicated once and referenced as many times as needed in the duplicate. For instance, if you are duplicating resource A that happens to have resource B referenced twice, you'll get a new resource A' referencing a new resource B' twice.


----




Duplicates this resource, deeply, like `duplicate()` when passing `true`, with extra control over how subresources are handled.


----



|void| **emit_changed**\ (\ ) `🔗`

Emits the `changed` signal. This method is called automatically for some built-in resources.

**Note:** For custom resources, it's recommended to call this method whenever a meaningful change occurs, such as a modified property. This ensures that custom [Object](class_object.md)\ s depending on the resource are properly updated.


```text
var damage:
    set(new_value):
        if damage != new_value:
            damage = new_value
            emit_changed()
```


----




Generates a unique identifier for a resource to be contained inside a [PackedScene](class_packedscene.md), based on the current date, time, and a random value. The returned string is only composed of letters (`a` to `y`) and numbers (`0` to `8`). See also `resource_scene_unique_id`.


----




From the internal cache for scene-unique IDs, returns the ID of this resource for the scene at `path`. If there is no entry, an empty string is returned. Useful to keep scene-unique IDs the same when implementing a VCS-friendly custom resource format by extending [ResourceFormatLoader](class_resourceformatloader.md) and [ResourceFormatSaver](class_resourceformatsaver.md).

**Note:** This method is only implemented when running in an editor context. At runtime, it returns an empty string.


----




If `resource_local_to_scene` is set to `true` and the resource has been loaded from a [PackedScene](class_packedscene.md) instantiation, returns the root [Node](class_node.md) of the scene where this resource is used. Otherwise, returns `null`.


----




Returns the [RID](class_rid.md) of this resource (or an empty RID). Many resources (such as [Texture2D](class_texture2d.md), [Mesh](class_mesh.md), and so on) are high-level abstractions of resources stored in a specialized server ([DisplayServer](class_displayserver.md), [RenderingServer](class_renderingserver.md), etc.), so this function will return the original [RID](class_rid.md).


----




Returns `true` if the resource is saved on disk as a part of another resource's file.


----



|void| **reset_state**\ (\ ) `🔗`

Makes the resource clear its non-exported properties. See also `_reset_state()`. Useful when implementing a custom resource format by extending [ResourceFormatLoader](class_resourceformatloader.md) and [ResourceFormatSaver](class_resourceformatsaver.md).


----



|void| **set_id_for_path**\ (\ path\: [String](class_string.md), id\: [String](class_string.md)\ ) `🔗`

In the internal cache for scene-unique IDs, sets the ID of this resource to `id` for the scene at `path`. If `id` is empty, the cache entry for `path` is cleared. Useful to keep scene-unique IDs the same when implementing a VCS-friendly custom resource format by extending [ResourceFormatLoader](class_resourceformatloader.md) and [ResourceFormatSaver](class_resourceformatsaver.md).

**Note:** This method is only implemented when running in an editor context.


----



|void| **set_path_cache**\ (\ path\: [String](class_string.md)\ ) `🔗`

Sets the resource's path to `path` without involving the resource cache. Useful for handling [CacheMode](class_resourceformatloader.md) values when implementing a custom resource format by extending [ResourceFormatLoader](class_resourceformatloader.md) and [ResourceFormatSaver](class_resourceformatsaver.md).


----



|void| **setup_local_to_scene**\ (\ ) `🔗`

**Deprecated:** This method should only be called internally.

Calls `_setup_local_to_scene()`. If `resource_local_to_scene` is set to `true`, this method is automatically called from [PackedScene.instantiate()](class_packedscene.md) by the newly duplicated resource within the scene instance.


----



|void| **take_over_path**\ (\ path\: [String](class_string.md)\ ) `🔗`

Sets the `resource_path` to `path`, potentially overriding an existing cache entry for this path. Further attempts to load an overridden resource by path will instead return this resource.

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Animation](class_animation.md) · [AnimationLibrary](class_animationlibrary.md) · [AnimationNode](class_animationnode.md) · [AnimationNodeStateMachinePlayback](class_animationnodestatemachineplayback.md) · [AnimationNodeStateMachineTransition](class_animationnodestatemachinetransition.md) · [AudioEffect](class_audioeffect.md) · [AudioStream](class_audiostream.md) · [BitMap](class_bitmap.md) · [BoneMap](class_bonemap.md) · [CameraAttributes](class_cameraattributes.md) · [CompositorEffect](class_compositoreffect.md) · [CryptoKey](class_cryptokey.md) · [Curve](class_curve.md) · [Curve2D](class_curve2d.md) · [Curve3D](class_curve3d.md) · [EditorNode3DGizmoPlugin](class_editornode3dgizmoplugin.md) · [EditorSettings](class_editorsettings.md) · [Environment](class_environment.md) · [Font](class_font.md) · [GDExtension](class_gdextension.md) · [GLTFAccessor](class_gltfaccessor.md) · [GLTFAnimation](class_gltfanimation.md)
