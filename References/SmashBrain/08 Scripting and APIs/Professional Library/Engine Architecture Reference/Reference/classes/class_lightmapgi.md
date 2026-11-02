---
title: "Godot 4.7 - LightmapGI"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_lightmapgi.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_lightmapgi.rst) · [Unmodified local source](../../Source%20Files/classes/class_lightmapgi.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# LightmapGI


**Inherits:** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Computes and stores baked lightmaps for fast global illumination.



## Description


The **LightmapGI** node is used to compute and store baked lightmaps. Lightmaps are used to provide high-quality indirect lighting with very little light leaking. **LightmapGI** can also provide rough reflections using spherical harmonics if `directional` is enabled. Dynamic objects can receive indirect lighting thanks to *light probes*, which can be automatically placed by setting `generate_probes_subdiv` to a value other than `GENERATE_PROBES_DISABLED`. Additional lightmap probes can also be added by creating [LightmapProbe](https://docs.godotengine.org/en/4.7/classes/class_lightmapprobe.html) nodes. The downside is that lightmaps are fully static and cannot be baked in an exported project. Baking a **LightmapGI** node is also slower compared to [VoxelGI](class_voxelgi.md).

**Procedural generation:** Lightmap baking functionality is only available in the editor. This means **LightmapGI** is not suited to procedurally generated or user-built levels. For procedurally generated or user-built levels, use [VoxelGI](class_voxelgi.md) or SDFGI instead (see [Environment.sdfgi_enabled](class_environment.md)).

**Performance:** **LightmapGI** provides the best possible run-time performance for global illumination. It is suitable for low-end hardware including integrated graphics and mobile devices.

**Note:** Due to how lightmaps work, most properties only have a visible effect once lightmaps are baked again.

**Note:** Lightmap baking on [CSGShape3D](class_csgshape3d.md)\ s and [PrimitiveMesh](class_primitivemesh.md)\ es is not supported, as these cannot store UV2 data required for baking.

**Note:** If no custom lightmappers are installed, **LightmapGI** can only be baked from devices that support the Forward+ or Mobile renderers.

**Note:** The **LightmapGI** node only bakes light data for child nodes of its parent. Nodes further up the hierarchy of the scene will not be baked.



## Tutorials


- [Using Lightmap global illumination](../tutorials/3d/global_illumination/using_lightmap_gi.md)



## Properties




```text
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                 | :ref:`bias<class_LightmapGI_property_bias>`                                           | ``0.0005``            |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                 | :ref:`bounce_indirect_energy<class_LightmapGI_property_bounce_indirect_energy>`       | ``1.0``               |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`                                     | :ref:`bounces<class_LightmapGI_property_bounces>`                                     | ``3``                 |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`CameraAttributes<class_CameraAttributes>`           | :ref:`camera_attributes<class_LightmapGI_property_camera_attributes>`                 |                       |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`                                     | :ref:`denoiser_range<class_LightmapGI_property_denoiser_range>`                       | ``10``                |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                 | :ref:`denoiser_strength<class_LightmapGI_property_denoiser_strength>`                 | ``0.1``               |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                   | :ref:`directional<class_LightmapGI_property_directional>`                             | ``false``             |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`                                 | :ref:`environment_custom_color<class_LightmapGI_property_environment_custom_color>`   | ``Color(1, 1, 1, 1)`` |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                 | :ref:`environment_custom_energy<class_LightmapGI_property_environment_custom_energy>` | ``1.0``               |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`Sky<class_Sky>`                                     | :ref:`environment_custom_sky<class_LightmapGI_property_environment_custom_sky>`       |                       |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`EnvironmentMode<enum_LightmapGI_EnvironmentMode>`   | :ref:`environment_mode<class_LightmapGI_property_environment_mode>`                   | ``1``                 |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`GenerateProbes<enum_LightmapGI_GenerateProbes>`     | :ref:`generate_probes_subdiv<class_LightmapGI_property_generate_probes_subdiv>`       | ``2``                 |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                   | :ref:`interior<class_LightmapGI_property_interior>`                                   | ``false``             |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`LightmapGIData<class_LightmapGIData>`               | :ref:`light_data<class_LightmapGI_property_light_data>`                               |                       |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`                                     | :ref:`max_texture_size<class_LightmapGI_property_max_texture_size>`                   | ``16384``             |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`BakeQuality<enum_LightmapGI_BakeQuality>`           | :ref:`quality<class_LightmapGI_property_quality>`                                     | ``1``                 |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`ShadowmaskMode<enum_LightmapGIData_ShadowmaskMode>` | :ref:`shadowmask_mode<class_LightmapGI_property_shadowmask_mode>`                     | ``0``                 |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                   | :ref:`supersampling<class_LightmapGI_property_supersampling>`                         | ``false``             |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                 | :ref:`supersampling_factor<class_LightmapGI_property_supersampling_factor>`           | ``2.0``               |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                 | :ref:`texel_scale<class_LightmapGI_property_texel_scale>`                             | ``1.0``               |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                   | :ref:`use_denoiser<class_LightmapGI_property_use_denoiser>`                           | ``true``              |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                                   | :ref:`use_texture_for_bounces<class_LightmapGI_property_use_texture_for_bounces>`     | ``true``              |
+-----------------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
```



----



## Enumerations




enum **BakeQuality**: `🔗`




Low bake quality (fastest bake times). The quality of this preset can be adjusted by changing [ProjectSettings.rendering/lightmapping/bake_quality/low_quality_ray_count](class_projectsettings.md) and [ProjectSettings.rendering/lightmapping/bake_quality/low_quality_probe_ray_count](class_projectsettings.md).




Medium bake quality (fast bake times). The quality of this preset can be adjusted by changing [ProjectSettings.rendering/lightmapping/bake_quality/medium_quality_ray_count](class_projectsettings.md) and [ProjectSettings.rendering/lightmapping/bake_quality/medium_quality_probe_ray_count](class_projectsettings.md).




High bake quality (slow bake times). The quality of this preset can be adjusted by changing [ProjectSettings.rendering/lightmapping/bake_quality/high_quality_ray_count](class_projectsettings.md) and [ProjectSettings.rendering/lightmapping/bake_quality/high_quality_probe_ray_count](class_projectsettings.md).




Highest bake quality (slowest bake times). The quality of this preset can be adjusted by changing [ProjectSettings.rendering/lightmapping/bake_quality/ultra_quality_ray_count](class_projectsettings.md) and [ProjectSettings.rendering/lightmapping/bake_quality/ultra_quality_probe_ray_count](class_projectsettings.md).


----



enum **GenerateProbes**: `🔗`




Don't generate lightmap probes for lighting dynamic objects.




Lowest level of subdivision (fastest bake times, smallest file sizes).




Low level of subdivision (fast bake times, small file sizes).




High level of subdivision (slow bake times, large file sizes).




Highest level of subdivision (slowest bake times, largest file sizes).


----



enum **BakeError**: `🔗`




Lightmap baking was successful.




Lightmap baking failed because the root node for the edited scene could not be accessed.




Lightmap baking failed as the lightmap data resource is embedded in a foreign resource.




Lightmap baking failed as there is no lightmapper available in this Godot build.




Lightmap baking failed as the [LightmapGIData](class_lightmapgidata.md) save path isn't configured in the resource.




Lightmap baking failed as there are no meshes whose [GeometryInstance3D.gi_mode](class_geometryinstance3d.md) is [GeometryInstance3D.GI_MODE_STATIC](class_geometryinstance3d.md) and with valid UV2 mapping in the current scene. You may need to select 3D scenes in the Import dock and change their global illumination mode accordingly.




Lightmap baking failed as the lightmapper failed to analyze some of the meshes marked as static for baking.




Lightmap baking failed as the resulting image couldn't be saved or imported by Godot after it was saved.




The user aborted the lightmap baking operation (typically by clicking the **Cancel** button in the progress dialog).




Lightmap baking failed as the maximum texture size is too small to fit some of the meshes marked for baking.




Lightmap baking failed as the lightmap is too small.




Lightmap baking failed as the lightmap was unable to fit into an atlas.


----



enum **EnvironmentMode**: `🔗`




Ignore environment lighting when baking lightmaps.




Use the scene's environment lighting when baking lightmaps.

**Note:** If baking lightmaps in a scene with no [WorldEnvironment](class_worldenvironment.md) node, this will act like `ENVIRONMENT_MODE_DISABLED`. The editor's preview sky and sun is *not* taken into account by **LightmapGI** when baking lightmaps.




Use `environment_custom_sky` as a source of environment lighting when baking lightmaps.




Use `environment_custom_color` multiplied by `environment_custom_energy` as a constant source of environment lighting when baking lightmaps.


----



## Property Descriptions






- |void| **set_bias**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_bias**\ (\ )

The bias to use when computing shadows. Increasing `bias` can fix shadow acne on the resulting baked lightmap, but can introduce peter-panning (shadows not connecting to their casters). Real-time [Light3D](class_light3d.md) shadows are not affected by this `bias` property.


----





- |void| **set_bounce_indirect_energy**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_bounce_indirect_energy**\ (\ )

The energy multiplier for each bounce. Higher values will make indirect lighting brighter. A value of `1.0` represents physically accurate behavior, but higher values can be used to make indirect lighting propagate more visibly when using a low number of bounces. This can be used to speed up bake times by lowering the number of `bounces` then increasing `bounce_indirect_energy`.

**Note:** `bounce_indirect_energy` only has an effect if `bounces` is set to a value greater than or equal to `1`.


----





- |void| **set_bounces**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_bounces**\ (\ )

Number of light bounces that are taken into account during baking. Higher values result in brighter, more realistic lighting, at the cost of longer bake times. If set to `0`, only environment lighting, direct light and emissive lighting is baked.


----





- |void| **set_camera_attributes**\ (\ value\: [CameraAttributes](class_cameraattributes.md)\ )
- [CameraAttributes](class_cameraattributes.md) **get_camera_attributes**\ (\ )

The [CameraAttributes](class_cameraattributes.md) resource that specifies exposure levels to bake at. Auto-exposure and non exposure properties will be ignored. Exposure settings should be used to reduce the dynamic range present when baking. If exposure is too high, the **LightmapGI** will have banding artifacts or may have over-exposure artifacts.


----





- |void| **set_denoiser_range**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_denoiser_range**\ (\ )

The distance in pixels from which the denoiser samples. Lower values preserve more details, but may give blotchy results if the lightmap quality is not high enough. Only effective if `use_denoiser` is `true` and [ProjectSettings.rendering/lightmapping/denoising/denoiser](class_projectsettings.md) is set to JNLM.


----





- |void| **set_denoiser_strength**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_denoiser_strength**\ (\ )

The strength of denoising step applied to the generated lightmaps. Only effective if `use_denoiser` is `true` and [ProjectSettings.rendering/lightmapping/denoising/denoiser](class_projectsettings.md) is set to JNLM.


----





- |void| **set_directional**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_directional**\ (\ )

If `true`, bakes lightmaps to contain directional information as spherical harmonics. This results in more realistic lighting appearance, especially with normal mapped materials and for lights that have their direct light baked ([Light3D.light_bake_mode](class_light3d.md) set to [Light3D.BAKE_STATIC](class_light3d.md) and with [Light3D.editor_only](class_light3d.md) set to `false`). The directional information is also used to provide rough reflections for static and dynamic objects. This has a small run-time performance cost as the shader has to perform more work to interpret the direction information from the lightmap. Directional lightmaps also take longer to bake and result in larger file sizes.

**Note:** The property's name has no relationship with [DirectionalLight3D](class_directionallight3d.md). `directional` works with all light types.


----





- |void| **set_environment_custom_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_environment_custom_color**\ (\ )

The color to use for environment lighting. Only effective if `environment_mode` is `ENVIRONMENT_MODE_CUSTOM_COLOR`.


----





- |void| **set_environment_custom_energy**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_environment_custom_energy**\ (\ )

The color multiplier to use for environment lighting. Only effective if `environment_mode` is `ENVIRONMENT_MODE_CUSTOM_COLOR`.


----





- |void| **set_environment_custom_sky**\ (\ value\: [Sky](class_sky.md)\ )
- [Sky](class_sky.md) **get_environment_custom_sky**\ (\ )

The sky to use as a source of environment lighting. Only effective if `environment_mode` is `ENVIRONMENT_MODE_CUSTOM_SKY`.


----





- |void| **set_environment_mode**\ (\ value\: `EnvironmentMode`\ )
- `EnvironmentMode` **get_environment_mode**\ (\ )

The environment mode to use when baking lightmaps.


----





- |void| **set_generate_probes**\ (\ value\: `GenerateProbes`\ )
- `GenerateProbes` **get_generate_probes**\ (\ )

The level of subdivision to use when automatically generating [LightmapProbe](https://docs.godotengine.org/en/4.7/classes/class_lightmapprobe.html)\ s for dynamic object lighting. Higher values result in more accurate indirect lighting on dynamic objects, at the cost of longer bake times and larger file sizes.

**Note:** Automatically generated [LightmapProbe](https://docs.godotengine.org/en/4.7/classes/class_lightmapprobe.html)\ s are not visible as nodes in the Scene tree dock, and cannot be modified this way after they are generated.

**Note:** Regardless of `generate_probes_subdiv`, direct lighting on dynamic objects is always applied using [Light3D](class_light3d.md) nodes in real-time.


----





- |void| **set_interior**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_interior**\ (\ )

If `true`, ignore environment lighting when baking lightmaps.


----





- |void| **set_light_data**\ (\ value\: [LightmapGIData](class_lightmapgidata.md)\ )
- [LightmapGIData](class_lightmapgidata.md) **get_light_data**\ (\ )

The [LightmapGIData](class_lightmapgidata.md) associated to this **LightmapGI** node. This resource is automatically created after baking, and is not meant to be created manually.


----





- |void| **set_max_texture_size**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_max_texture_size**\ (\ )

The maximum texture size for the generated texture atlas. Higher values will result in fewer slices being generated, but may not work on all hardware as a result of hardware limitations on texture sizes. Leave `max_texture_size` at its default value of `16384` if unsure.


----





- |void| **set_bake_quality**\ (\ value\: `BakeQuality`\ )
- `BakeQuality` **get_bake_quality**\ (\ )

The quality preset to use when baking lightmaps. This affects bake times, but output file sizes remain mostly identical across quality levels.

To further speed up bake times, decrease `bounces`, disable `use_denoiser` and/or decrease `texel_scale`.

To further increase quality, enable `supersampling` and/or increase `texel_scale`.


----





- |void| **set_shadowmask_mode**\ (\ value\: [ShadowmaskMode](class_lightmapgidata.md)\ )
- [ShadowmaskMode](class_lightmapgidata.md) **get_shadowmask_mode**\ (\ )

**Experimental:** This property may be changed or removed in future versions.

The shadowmasking policy to use for directional shadows on static objects that are baked with this **LightmapGI** instance.

Shadowmasking allows [DirectionalLight3D](class_directionallight3d.md) nodes to cast shadows even outside the range defined by their [DirectionalLight3D.directional_shadow_max_distance](class_directionallight3d.md) property. This is done by baking a texture that contains a shadowmap for the directional light, then using this texture according to the current shadowmask mode.

**Note:** The shadowmask texture is only created if `shadowmask_mode` is not [LightmapGIData.SHADOWMASK_MODE_NONE](class_lightmapgidata.md). To see a difference, you need to bake lightmaps again after switching from [LightmapGIData.SHADOWMASK_MODE_NONE](class_lightmapgidata.md) to any other mode.


----





- |void| **set_supersampling_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_supersampling_enabled**\ (\ )

If `true`, lightmaps are baked with the texel scale multiplied with `supersampling_factor` and downsampled before saving the lightmap (so the effective texel density is identical to having supersampling disabled).

Supersampling provides increased lightmap quality with less noise, smoother shadows and better shadowing of small-scale features in objects. However, it may result in significantly increased bake times and memory usage while baking lightmaps. Padding is automatically adjusted to avoid increasing light leaking.


----





- |void| **set_supersampling_factor**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_supersampling_factor**\ (\ )

The factor by which the texel density is multiplied for supersampling. For best results, use an integer value. While fractional values are allowed, they can result in increased light leaking and a blurry lightmap.

Higher values may result in better quality, but also increase bake times and memory usage while baking.

See `supersampling` for more information.


----





- |void| **set_texel_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_texel_scale**\ (\ )

Scales the lightmap texel density of all meshes for the current bake. This is a multiplier that builds upon the existing lightmap texel size defined in each imported 3D scene, along with the per-mesh density multiplier (which is designed to be used when the same mesh is used at different scales). Lower values will result in faster bake times.

For example, doubling `texel_scale` doubles the lightmap texture resolution for all objects *on each axis*, so it will *quadruple* the texel count.


----





- |void| **set_use_denoiser**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_using_denoiser**\ (\ )

If `true`, uses a GPU-based denoising algorithm on the generated lightmap. This eliminates most noise within the generated lightmap at the cost of longer bake times. File sizes are generally not impacted significantly by the use of a denoiser, although lossless compression may do a better job at compressing a denoised image.


----





- |void| **set_use_texture_for_bounces**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_using_texture_for_bounces**\ (\ )

If `true`, a texture with the lighting information will be generated to speed up the generation of indirect lighting at the cost of some accuracy. The geometry might exhibit extra light leak artifacts when using low resolution lightmaps or UVs that stretch the lightmap significantly across surfaces. Leave `use_texture_for_bounces` at its default value of `true` if unsure.

**Note:** `use_texture_for_bounces` only has an effect if `bounces` is set to a value greater than or equal to `1`.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [VoxelGI](class_voxelgi.md) · [Environment](class_environment.md) · [CSGShape3D](class_csgshape3d.md) · [PrimitiveMesh](class_primitivemesh.md) · [float](class_float.md) · [int](class_int.md) · [CameraAttributes](class_cameraattributes.md) · [bool](class_bool.md) · [Color](class_color.md) · [Sky](class_sky.md) · [LightmapGIData](class_lightmapgidata.md) · [ProjectSettings](class_projectsettings.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [WorldEnvironment](class_worldenvironment.md) · [Light3D](class_light3d.md) · [DirectionalLight3D](class_directionallight3d.md) · [Using Lightmap global illumination](../tutorials/3d/global_illumination/using_lightmap_gi.md)
