---
title: "Godot 4.7 - GeometryInstance3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_geometryinstance3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_geometryinstance3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_geometryinstance3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GeometryInstance3D


**Inherits:** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [CPUParticles3D](class_cpuparticles3d.md), [CSGShape3D](class_csgshape3d.md), [GPUParticles3D](class_gpuparticles3d.md), [Label3D](class_label3d.md), [MeshInstance3D](class_meshinstance3d.md), [MultiMeshInstance3D](https://docs.godotengine.org/en/4.7/classes/class_multimeshinstance3d.html), [SpriteBase3D](class_spritebase3d.md)

Base node for geometry-based visual instances.



## Description


Base node for geometry-based visual instances. Shares some common functionality like visibility and custom materials.



## Tutorials


- [Visibility ranges (HLOD)](../tutorials/3d/visibility_ranges.md)



## Properties




```text
+---------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------------+
| :ref:`ShadowCastingSetting<enum_GeometryInstance3D_ShadowCastingSetting>`       | :ref:`cast_shadow<class_GeometryInstance3D_property_cast_shadow>`                                     | ``1``                      |
+---------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------------+
| :ref:`AABB<class_AABB>`                                                         | :ref:`custom_aabb<class_GeometryInstance3D_property_custom_aabb>`                                     | ``AABB(0, 0, 0, 0, 0, 0)`` |
+---------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                                                       | :ref:`extra_cull_margin<class_GeometryInstance3D_property_extra_cull_margin>`                         | ``0.0``                    |
+---------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------------+
| :ref:`LightmapScale<enum_GeometryInstance3D_LightmapScale>`                     | :ref:`gi_lightmap_scale<class_GeometryInstance3D_property_gi_lightmap_scale>`                         | ``0``                      |
+---------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                                                       | :ref:`gi_lightmap_texel_scale<class_GeometryInstance3D_property_gi_lightmap_texel_scale>`             | ``1.0``                    |
+---------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------------+
| :ref:`GIMode<enum_GeometryInstance3D_GIMode>`                                   | :ref:`gi_mode<class_GeometryInstance3D_property_gi_mode>`                                             | ``1``                      |
+---------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------------+
| :ref:`bool<class_bool>`                                                         | :ref:`ignore_occlusion_culling<class_GeometryInstance3D_property_ignore_occlusion_culling>`           | ``false``                  |
+---------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                                                       | :ref:`lod_bias<class_GeometryInstance3D_property_lod_bias>`                                           | ``1.0``                    |
+---------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Material<class_Material>`                                                 | :ref:`material_overlay<class_GeometryInstance3D_property_material_overlay>`                           |                            |
+---------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------------+
| :ref:`Material<class_Material>`                                                 | :ref:`material_override<class_GeometryInstance3D_property_material_override>`                         |                            |
+---------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                                                       | :ref:`transparency<class_GeometryInstance3D_property_transparency>`                                   | ``0.0``                    |
+---------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                                                       | :ref:`visibility_range_begin<class_GeometryInstance3D_property_visibility_range_begin>`               | ``0.0``                    |
+---------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                                                       | :ref:`visibility_range_begin_margin<class_GeometryInstance3D_property_visibility_range_begin_margin>` | ``0.0``                    |
+---------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                                                       | :ref:`visibility_range_end<class_GeometryInstance3D_property_visibility_range_end>`                   | ``0.0``                    |
+---------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------------+
| :ref:`float<class_float>`                                                       | :ref:`visibility_range_end_margin<class_GeometryInstance3D_property_visibility_range_end_margin>`     | ``0.0``                    |
+---------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------------+
| :ref:`VisibilityRangeFadeMode<enum_GeometryInstance3D_VisibilityRangeFadeMode>` | :ref:`visibility_range_fade_mode<class_GeometryInstance3D_property_visibility_range_fade_mode>`       | ``0``                      |
+---------------------------------------------------------------------------------+-------------------------------------------------------------------------------------------------------+----------------------------+
```




## Methods




```text
+-------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Variant<class_Variant>` | :ref:`get_instance_shader_parameter<class_GeometryInstance3D_method_get_instance_shader_parameter>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                                |
+-------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`set_instance_shader_parameter<class_GeometryInstance3D_method_set_instance_shader_parameter>`\ (\ name\: :ref:`StringName<class_StringName>`, value\: :ref:`Variant<class_Variant>`\ ) |
+-------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **ShadowCastingSetting**: `🔗`




Will not cast any shadows. Use this to improve performance for small geometry that is unlikely to cast noticeable shadows (such as debris).




Will cast shadows from all visible faces in the GeometryInstance3D.

Will take culling into account, so faces not being rendered will not be taken into account when shadow casting.




Will cast shadows from all visible faces in the GeometryInstance3D.

Will not take culling into account, so all faces will be taken into account when shadow casting.




Will only show the shadows casted from this object.

In other words, the actual mesh will not be visible, only the shadows casted from the mesh will be.


----



enum **GIMode**: `🔗`




Disabled global illumination mode. Use for dynamic objects that do not contribute to global illumination (such as characters). When using [VoxelGI](class_voxelgi.md) and SDFGI, the geometry will *receive* indirect lighting and reflections but the geometry will not be considered in GI baking.




Baked global illumination mode. Use for static objects that contribute to global illumination (such as level geometry). This GI mode is effective when using [VoxelGI](class_voxelgi.md), SDFGI and [LightmapGI](class_lightmapgi.md).




Dynamic global illumination mode. Use for dynamic objects that contribute to global illumination. This GI mode is only effective when using [VoxelGI](class_voxelgi.md), but it has a higher performance impact than `GI_MODE_STATIC`. When using other GI methods, this will act the same as `GI_MODE_DISABLED`. When using [LightmapGI](class_lightmapgi.md), the object will receive indirect lighting using lightmap probes instead of using the baked lightmap texture.


----



enum **LightmapScale**: `🔗`




**Deprecated:** Use `gi_lightmap_texel_scale` instead.

The standard texel density for lightmapping with [LightmapGI](class_lightmapgi.md).




**Deprecated:** Use `gi_lightmap_texel_scale` instead.

Multiplies texel density by 2× for lightmapping with [LightmapGI](class_lightmapgi.md). To ensure consistency in texel density, use this when scaling a mesh by a factor between 1.5 and 3.0.




**Deprecated:** Use `gi_lightmap_texel_scale` instead.

Multiplies texel density by 4× for lightmapping with [LightmapGI](class_lightmapgi.md). To ensure consistency in texel density, use this when scaling a mesh by a factor between 3.0 and 6.0.




**Deprecated:** Use `gi_lightmap_texel_scale` instead.

Multiplies texel density by 8× for lightmapping with [LightmapGI](class_lightmapgi.md). To ensure consistency in texel density, use this when scaling a mesh by a factor greater than 6.0.




**Deprecated:** Use `gi_lightmap_texel_scale` instead.

Represents the size of the `LightmapScale` enum.


----



enum **VisibilityRangeFadeMode**: `🔗`




Will not fade itself nor its visibility dependencies, hysteresis will be used instead. This is the fastest approach to manual LOD, but it can result in noticeable LOD transitions depending on how the LOD meshes are authored. See `visibility_range_begin` and [Node3D.visibility_parent](class_node3d.md) for more information.




Will fade-out itself when reaching the limits of its own visibility range. This is slower than `VISIBILITY_RANGE_FADE_DISABLED`, but it can provide smoother transitions. The fading range is determined by `visibility_range_begin_margin` and `visibility_range_end_margin`.

**Note:** Only supported when using the Forward+ rendering method. When using the Mobile or Compatibility rendering method, this mode acts like `VISIBILITY_RANGE_FADE_DISABLED` but with hysteresis disabled.




Will fade-in its visibility dependencies (see [Node3D.visibility_parent](class_node3d.md)) when reaching the limits of its own visibility range. This is slower than `VISIBILITY_RANGE_FADE_DISABLED`, but it can provide smoother transitions. The fading range is determined by `visibility_range_begin_margin` and `visibility_range_end_margin`.

**Note:** Only supported when using the Forward+ rendering method. When using the Mobile or Compatibility rendering method, this mode acts like `VISIBILITY_RANGE_FADE_DISABLED` but with hysteresis disabled.


----



## Property Descriptions






- |void| **set_cast_shadows_setting**\ (\ value\: `ShadowCastingSetting`\ )
- `ShadowCastingSetting` **get_cast_shadows_setting**\ (\ )

The mode used to cast shadows from this instance.


----





- |void| **set_custom_aabb**\ (\ value\: [AABB](class_aabb.md)\ )
- [AABB](class_aabb.md) **get_custom_aabb**\ (\ )

Overrides the bounding box of this node with a custom one. This can be used to avoid the expensive [AABB](class_aabb.md) recalculation that happens when a skeleton is used with a [MeshInstance3D](class_meshinstance3d.md) or to have precise control over the [MeshInstance3D](class_meshinstance3d.md)'s bounding box. To use the default AABB, set value to an [AABB](class_aabb.md) with all fields set to `0.0`. To avoid frustum culling, set `custom_aabb` to a very large AABB that covers your entire game world such as `AABB(-10000, -10000, -10000, 20000, 20000, 20000)`. To disable all forms of culling (including occlusion and layer culling), call [RenderingServer.instance_set_ignore_culling()](class_renderingserver.md) on the **GeometryInstance3D**'s [RID](class_rid.md).


----





- |void| **set_extra_cull_margin**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_extra_cull_margin**\ (\ )

The extra distance added to the GeometryInstance3D's bounding box ([AABB](class_aabb.md)) to increase its cull box.


----





- |void| **set_lightmap_scale**\ (\ value\: `LightmapScale`\ )
- `LightmapScale` **get_lightmap_scale**\ (\ )

**Deprecated:** Use `gi_lightmap_texel_scale` instead.

The texel density to use for lightmapping in [LightmapGI](class_lightmapgi.md).


----





- |void| **set_lightmap_texel_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_lightmap_texel_scale**\ (\ )

The texel density to use for lightmapping in [LightmapGI](class_lightmapgi.md). Greater scale values provide higher resolution in the lightmap, which can result in sharper shadows for lights that have both direct and indirect light baked. However, greater scale values will also increase the space taken by the mesh in the lightmap texture, which increases the memory, storage, and bake time requirements. When using a single mesh at different scales, consider adjusting this value to keep the lightmap texel density consistent across meshes.

For example, doubling `gi_lightmap_texel_scale` doubles the lightmap texture resolution for this object *on each axis*, so it will *quadruple* the texel count.


----





- |void| **set_gi_mode**\ (\ value\: `GIMode`\ )
- `GIMode` **get_gi_mode**\ (\ )

The global illumination mode to use for the whole geometry. To avoid inconsistent results, use a mode that matches the purpose of the mesh during gameplay (static/dynamic).

**Note:** Lights' bake mode will also affect the global illumination rendering. See [Light3D.light_bake_mode](class_light3d.md).


----





- |void| **set_ignore_occlusion_culling**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_ignoring_occlusion_culling**\ (\ )

If `true`, disables occlusion culling for this instance. Useful for gizmos that must be rendered even when occlusion culling is in use.

**Note:** `ignore_occlusion_culling` does not affect frustum culling (which is what happens when an object is not visible given the camera's angle). To avoid frustum culling, set `custom_aabb` to a very large AABB that covers your entire game world such as `AABB(-10000, -10000, -10000, 20000, 20000, 20000)`.


----





- |void| **set_lod_bias**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_lod_bias**\ (\ )

Changes how quickly the mesh transitions to a lower level of detail. A value of 0 will force the mesh to its lowest level of detail, a value of 1 will use the default settings, and larger values will keep the mesh in a higher level of detail at farther distances.

Useful for testing level of detail transitions in the editor.


----





- |void| **set_material_overlay**\ (\ value\: [Material](class_material.md)\ )
- [Material](class_material.md) **get_material_overlay**\ (\ )

The material overlay for the whole geometry.

If a material is assigned to this property, it will be rendered on top of any other active material for all the surfaces.


----





- |void| **set_material_override**\ (\ value\: [Material](class_material.md)\ )
- [Material](class_material.md) **get_material_override**\ (\ )

The material override for the whole geometry.

If a material is assigned to this property, it will be used instead of any material set in any material slot of the mesh.


----





- |void| **set_transparency**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_transparency**\ (\ )

The transparency applied to the whole geometry (as a multiplier of the materials' existing transparency). `0.0` is fully opaque, while `1.0` is fully transparent. Values greater than `0.0` (exclusive) will force the geometry's materials to go through the transparent pipeline, which is slower to render and can exhibit rendering issues due to incorrect transparency sorting. However, unlike using a transparent material, setting `transparency` to a value greater than `0.0` (exclusive) will *not* disable shadow rendering.

In spatial shaders, `1.0 - transparency` is set as the default value of the `ALPHA` built-in.

**Note:** `transparency` is clamped between `0.0` and `1.0`, so this property cannot be used to make transparent materials more opaque than they originally are.

**Note:** Only supported when using the Forward+ rendering method. When using the Mobile or Compatibility rendering method, `transparency` is ignored and is considered as always being `0.0`.


----





- |void| **set_visibility_range_begin**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_visibility_range_begin**\ (\ )

Starting distance from which the GeometryInstance3D will be visible, taking `visibility_range_begin_margin` into account as well. The default value of 0 is used to disable the range check.


----





- |void| **set_visibility_range_begin_margin**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_visibility_range_begin_margin**\ (\ )

Margin for the `visibility_range_begin` threshold. The GeometryInstance3D will only change its visibility state when it goes over or under the `visibility_range_begin` threshold by this amount.

If `visibility_range_fade_mode` is `VISIBILITY_RANGE_FADE_DISABLED`, this acts as a hysteresis distance. If `visibility_range_fade_mode` is `VISIBILITY_RANGE_FADE_SELF` or `VISIBILITY_RANGE_FADE_DEPENDENCIES`, this acts as a fade transition distance and must be set to a value greater than `0.0` for the effect to be noticeable.


----





- |void| **set_visibility_range_end**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_visibility_range_end**\ (\ )

Distance from which the GeometryInstance3D will be hidden, taking `visibility_range_end_margin` into account as well. The default value of 0 is used to disable the range check.


----





- |void| **set_visibility_range_end_margin**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_visibility_range_end_margin**\ (\ )

Margin for the `visibility_range_end` threshold. The GeometryInstance3D will only change its visibility state when it goes over or under the `visibility_range_end` threshold by this amount.

If `visibility_range_fade_mode` is `VISIBILITY_RANGE_FADE_DISABLED`, this acts as a hysteresis distance. If `visibility_range_fade_mode` is `VISIBILITY_RANGE_FADE_SELF` or `VISIBILITY_RANGE_FADE_DEPENDENCIES`, this acts as a fade transition distance and must be set to a value greater than `0.0` for the effect to be noticeable.


----





- |void| **set_visibility_range_fade_mode**\ (\ value\: `VisibilityRangeFadeMode`\ )
- `VisibilityRangeFadeMode` **get_visibility_range_fade_mode**\ (\ )

Controls which instances will be faded when approaching the limits of the visibility range.


----



## Method Descriptions





Get the value of a shader parameter as set on this instance.


----



|void| **set_instance_shader_parameter**\ (\ name\: [StringName](class_stringname.md), value\: [Variant](class_variant.md)\ ) `🔗`

Set the value of a shader uniform for this instance only (`per-instance uniform <../tutorials/shaders/shader_reference/shading_language.html#per-instance-uniforms>`__). See also [ShaderMaterial.set_shader_parameter()](class_shadermaterial.md) to assign a uniform on all instances using the same [ShaderMaterial](class_shadermaterial.md).

**Note:** For a shader uniform to be assignable on a per-instance basis, it *must* be defined with `instance uniform ...` rather than `uniform ...` in the shader code.

**Note:** `name` is case-sensitive and must match the name of the uniform in the code exactly (not the capitalized name in the inspector).

**Note:** Per-instance shader uniforms are only available in Spatial and CanvasItem shaders, but not for Fog, Sky, or Particles shaders.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [CPUParticles3D](class_cpuparticles3d.md) · [CSGShape3D](class_csgshape3d.md) · [GPUParticles3D](class_gpuparticles3d.md) · [Label3D](class_label3d.md) · [MeshInstance3D](class_meshinstance3d.md) · [SpriteBase3D](class_spritebase3d.md) · [AABB](class_aabb.md) · [float](class_float.md) · [bool](class_bool.md) · [Material](class_material.md) · [Variant](class_variant.md) · [StringName](class_stringname.md) · [VoxelGI](class_voxelgi.md) · [LightmapGI](class_lightmapgi.md) · [RenderingServer](class_renderingserver.md) · [RID](class_rid.md) · [Light3D](class_light3d.md) · [ShaderMaterial](class_shadermaterial.md) · [Visibility ranges (HLOD)](../tutorials/3d/visibility_ranges.md)
