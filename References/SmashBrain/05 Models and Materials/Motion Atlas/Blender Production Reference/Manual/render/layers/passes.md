---
title: "Passes"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/layers/passes.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/layers/passes.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/layers/passes.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.RenderLayer`. ^rst-baa01ac6b6cc7bf2

# Passes

Section anchor. ^rst-ae18178daefdfa21

**UI reference**
:Panel:     **Properties → View Layer → Passes**
A *Pass* is a type of intermediate rendering information that's extracted as a separate image.
Examples include the diffuse colors of the objects in the scene, the light distribution,
the depth map, and the normal map.

These images can be accessed using the [Render Layers Node](../../compositing/types/input/scene/render_layers.md)
in the [Compositor](../../editors/compositor.md) and combined in a custom way that replaces the standard one.

Reference anchor: `render_layers_passes_data`. ^rst-6a5b0a888ea13c35

## Data

Section anchor. ^rst-eb8f489bdbdf303e

**Include**
Reference anchor: `bpy.types.ViewLayer.use_pass_combined`. ^rst-faa4ea97df378175

**Combined **Cycles**, **EEVEE**, **Workbench****
The render output before any compositing is applied.

Reference anchor: `bpy.types.ViewLayer.use_pass_z`. ^rst-1afb560ed07f0dc2

**Depth **Cycles**, **EEVEE**, **Workbench****
Distance to the nearest visible surface.
Can be used with the [Defocus Node](../../compositing/types/filter/blur/defocus.md)
for a fake [Depth of Field](../../glossary/index.md#^rst-928a1bd64a119d91) effect.

**Note**
This pass produces noisy results if the render itself uses Depth of Field
or motion blur. Use the Mist pass for a cleaner image.

Reference anchor: `bpy.types.ViewLayer.use_pass_mist`. ^rst-88f0d7a2c9ad9c8c

**Mist **Cycles**, **EEVEE****
Distance to the nearest visible surface, mapped to the 0.0 - 1.0 range.
When enabled, settings become available in the
[World tab](../eevee/world_settings.md#^rst-cdea177d44b08b2f).

This pass can be used to fade out objects that are farther away.
An alternative is using the *Volume* slot of the
[World Output](../shader_nodes/output/world.md) shading node.

Reference anchor: `bpy.types.ViewLayer.use_pass_position`. ^rst-97441c3d7246417b

**Position **Cycles**, **EEVEE****
Positions in world space.

Reference anchor: `bpy.types.ViewLayer.use_pass_normal`. ^rst-a1892200b4cd20a2

**Normal **Cycles**, **EEVEE****
Surface normals in world space.

Reference anchor: `bpy.types.ViewLayer.use_pass_vector`. ^rst-2fe4398129da5835

**Vector **Cycles**, **EEVEE****
Motion vectors for the [Vector Blur Node](../../compositing/types/filter/blur/vector_blur.md).
The four components consist of 2D vectors giving the screen-space motion
based on the next and previous frames.

This pass is disabled when [Motion Blur](../cycles/render_settings/motion_blur.md#^rst-fd731c6de5e6dfe6) is enabled.

Reference anchor: `bpy.types.ViewLayer.use_pass_uv`. ^rst-96c95654bd25fe5c

**UV **Cycles****
The UV coordinates within each object's
[active UV map](../../modeling/meshes/uv/uv_texture_spaces.md#^rst-8ee1c0372bfd36da),
represented through the red and green channels of the image.
(The blue channel stores a constant value of 1 and does not hold any information.)
Can be used with the [Map UV Node](../../compositing/types/transform/map_uv.md).

Reference anchor: `bpy.types.ViewLayer.use_pass_grease_pencil`. ^rst-2b1226c50b37a720

**Grease Pencil **Cycles**, **EEVEE**, **Workbench****
Outputs only the visible (non-occluded) strokes and fills from the
[Grease Pencil](../../grease_pencil/index.md) engine into a separate image layer.

This pass is useful for compositing workflows where you want to isolate, enhance, or apply
effects to Grease Pencil elements separately from the rest of the render.

**Note**
For most scenes, blending this pass over the rest of the image
using an *Alpha Over* node will reproduce the *Combined* render result.
However, some blending modes in Grease Pencil can modify the chromaticity of the alpha channel.
In these cases, compositing the *Grease Pencil* pass separately can produce different results.

Reference anchor: `bpy.types.CyclesRenderLayerSettings.denoising_store_passes`. ^rst-ba860778e9725d05

Reference anchor: `bpy.types.ViewLayerEEVEE.denoising_store_passes`. ^rst-3e9567331700cd01

**Denoising Data **Cycles**, **EEVEE****
Includes auxiliary passes used for denoising, along with the combined image before denoising.
These passes can be used with the [Denoise Node](../../compositing/types/filter/denoise.md)
as an alternative to [automatic denoising](../cycles/render_settings/sampling.md#^rst-323f9aa0d1c24294).

    - *Noisy Image* -- The combined render result before any denoising is applied.
    - *Denoising Albedo* -- The diffuse base color of surfaces without lighting or shading.
    - *Denoising Specular Albedo* -- The specular base color,
representing reflective surface color without lighting.
    - *Denoising Normal* -- Surface normals used to preserve edges and fine detail during denoising.
    - *Denoising Roughness* -- Surface roughness values used to improve denoising of glossy reflections.
    - *Denoising Depth* -- Distance from the camera, used to help preserve depth-based detail.

These passes provide additional information to the denoiser,
resulting in higher-quality output compared to using the noisy image alone.

**Note**
These passes increase memory usage and render time.
Enable them only when denoising in the Compositor is required.

**Indexes**
Reference anchor: `bpy.types.ViewLayer.use_pass_object_index`. ^rst-2b0a0be575b65e58

**Object Index **Cycles****
A map where each pixel stores the user-defined ID of the object at that pixel.
This map can be converted into a mask for a particular object using the
[ID Mask Node](../../compositing/types/mask/id_mask.md).

Reference anchor: `bpy.types.ViewLayer.use_pass_material_index`. ^rst-d96c6b582ae1e186

**Material Index **Cycles****
A map where each pixel stores the user-defined ID of the material at that pixel.
This map can be converted into a mask for a particular material using the
ID Mask Node.

**Note: The Depth, Position, Object Index, and Material Index passes are not anti-aliased.**
**Debug**
**Render Time **Cycles****
An estimate for how long in milliseconds each pixel took to render.
Note, this pass is not supported on GPU rendering.
**Sample Count **Cycles****
Number of samples calculated for each pixel, divided by the maximum number of samples.
Used to analyze [adaptive sampling](../cycles/render_settings/sampling.md#^rst-5ca90d3c40d65572).

Reference anchor: `bpy.types.ViewLayer.pass_alpha_threshold`. ^rst-8cf796182ebadd18

**Alpha Threshold **Cycles****
The Depth, Position, Normal, Vector, UV, and Index passes are only affected by surfaces with an opacity
equal to or higher than this threshold. With value 0.0, the first surface hit will always write to these passes
regardless of opacity. With higher values, surfaces that are mostly transparent will be skipped until
an opaque surface is encountered.

Reference anchor: `render_layers_passes_light`. ^rst-88b830c55eb822c4

## Light

Section anchor. ^rst-df41eae3f7f98180

### Cycles

Section anchor. ^rst-1cbb18f4b8660ffd

**Diffuse**
Reference anchor: `bpy.types.ViewLayer.use_pass_diffuse_direct`. ^rst-ae3d3c05075ca2bf

**Direct**
The intensity and color of light that hit a surface with a Diffuse or Subsurface
Scattering BSDF and did not yet bounce off/pass through any other surface
(ignoring [Transparent](../shader_nodes/shader/transparent.md) ones).
The color of the surface itself is not included.

Reference anchor: `bpy.types.ViewLayer.use_pass_diffuse_indirect`. ^rst-ee4c796c5f62ec62

**Indirect**
The intensity and color of light that hit a surface with a Diffuse or Subsurface
Scattering BSDF and already bounced off/passed through another surface before
(ignoring Transparent ones).
The color of the surface itself is not included.

Reference anchor: `bpy.types.ViewLayer.use_pass_diffuse_color`. ^rst-efb523a2c2ee47fe

**Color**
The colors of Diffuse and Subsurface Scattering BSDFs,
modified by any [Mix](../shader_nodes/shader/mix.md) and
[Add](../shader_nodes/shader/add.md) Shader nodes.
The intensity and color of light are not included.

Reference anchor: `bpy.types.ViewLayer.use_pass_glossy_direct`. ^rst-e3f80b91ab681bf0

Reference anchor: `bpy.types.ViewLayer.use_pass_glossy_indirect`. ^rst-bf2adaa95879da61

Reference anchor: `bpy.types.ViewLayer.use_pass_glossy_color`. ^rst-0d372162609c6aec

**Glossy**
**Direct, Indirect, Color**
Same as above, but for glossy BSDFs.

Reference anchor: `bpy.types.ViewLayer.use_pass_transmission_direct`. ^rst-06fc230ebc816e10

Reference anchor: `bpy.types.ViewLayer.use_pass_transmission_indirect`. ^rst-71d2a6fe08b3826d

Reference anchor: `bpy.types.ViewLayer.use_pass_transmission_color`. ^rst-cfb89130514cbe98

**Transmission**
**Direct, Indirect, Color**
Same as above, but for transmissive BSDFs.

The *Transparent* BSDF is not included; see [Light Paths](../cycles/render_settings/light_paths.md)
for details. To create a transparent surface that does get included in this pass,
use a [Glass BSDF](../shader_nodes/shader/glass.md) with the IOR set to 1.

**Volume**
**Direct, Indirect**
Same as above, but for volumetric BSDFs.

**Other**
Reference anchor: `bpy.types.ViewLayer.use_pass_emit`. ^rst-c1b25c48fd0ad410

**Emission**
Emission from directly visible surfaces.

Reference anchor: `bpy.types.ViewLayer.use_pass_environment`. ^rst-4e7f87fe5b7c3579

**Environment**
Emission from the directly visible [World Environment](../lights/world.md). When the
[Film](../cycles/render_settings/film.md) is set to Transparent (meaning the world is excluded
from the final render), this pass can be used to get the environment color and composite it back in.

Reference anchor: `bpy.types.ViewLayer.use_pass_ambient_occlusion`. ^rst-3155f15f5e284db7

**Ambient Occlusion**
Ambient occlusion from directly visible surfaces. This is a grayscale pass with values that go
from 0 (fully occluded) to 1 (fully exposed), making it suitable for multiplying with a color
image in the Compositor (see [Mix Color](../../compositing/types/color/mix_color.md)).

As an alternative to this pass, it's also possible to use the
[Ambient Occlusion Node](../shader_nodes/input/ao.md) in materials.

**Shadow Catcher**
Shadows collected by objects with the [bpy.types.Object.is_shadow_catcher](../cycles/object_settings/object_data.md#^rst-08fc391d2a1d694d) option enabled.
Can be multiplied with existing footage to (for example) have a rendered object cast a shadow
on recorded ground.

Reference anchor: `render_layers_passes_light_eevee`. ^rst-c2a40b1dcd049226

### EEVEE

Section anchor. ^rst-afbe8b3e8b3f03c4

**Diffuse**
**Light**
The intensity and color of light that hit a surface with a Diffuse or Subsurface
Scattering BSDF. The color of the surface itself is not included.
**Color**
The colors of Diffuse and Subsurface Scattering BSDFs,
modified by any [Mix](../shader_nodes/shader/mix.md) and
[Add](../shader_nodes/shader/add.md) Shader nodes.
The intensity and color of light are not included.

**Specular**
**Light, Color**
Same as above, but for specular BSDFs.

Reference anchor: `bpy.types.ViewLayerEEVEE.use_pass_volume_direct`. ^rst-858efed5a0780b84

**Volume**
**Light**
Contains [Volume objects](../../modeling/volumes/introduction.md), as well as any
volumes generated by the volume shader nodes
([Principled Volume](../shader_nodes/shader/volume_principled.md),
[Volume Absorption](../shader_nodes/shader/volume_absorption.md),
and [Volume Scatter](../shader_nodes/shader/volume_scatter.md)), whether they're
used in a material or in the World background.

**Other**
**Emission**
Emission from directly visible surfaces.
**Environment**
Emission from the directly visible [World Environment](../lights/world.md). When the
[Film](../cycles/render_settings/film.md) is set to Transparent (meaning the world is excluded
from the final render), this pass can be used to get the environment color and composite it back in.
**Shadow**
A pass that's black for areas that don't receive direct light and white for ones that do.
Mostly useful for compositing objects with shadow into existing footage.
**Ambient Occlusion**
Ambient occlusion from directly visible surfaces. This is a grayscale pass with values that go
from 0 (fully occluded) to 1 (fully exposed), making it suitable for multiplying with a color
image in the Compositor (see [Mix Color](../../compositing/types/color/mix_color.md)).

As an alternative to this pass, it's also possible to use the
[Ambient Occlusion Node](../shader_nodes/input/ao.md) in materials.

Reference anchor: `bpy.types.ViewLayerEEVEE.use_pass_transparent`. ^rst-a59b4134487f27c7

**Transparent**
Contains [Blended](../eevee/material_settings.md#^rst-0f2f1a57481d8afb) surfaces,
so they can be adjusted in the Compositor and later mixed with opaque passes.

This pass only supports grayscale opacity.
Colored opacity will show differently than in the Combined pass.

Reference anchor: `bpy.types.ViewLayerEEVEE.ambient_occlusion_distance`. ^rst-b5877103ac40a4d2

**Occlusion Distance**
Maximum distance for objects to contribute to the Ambient Occlusion pass.

Reference anchor: `render_layers_passes_cryptomatte`. ^rst-97a8bf55f7dcef2d

## Cryptomatte

Section anchor. ^rst-f4559c4b3c25d455

Cryptomatte is an image standard to efficiently create masks for specific objects or materials.
Its purpose is the same as the *Object Index* and *Material Index* passes,
but it has several advantages: it's easier to set up, can be used with other
compositing software than Blender, and supports multiple objects per pixel.
Specifically, it works with transparency, as well as motion blur and depth of field
when using Cycles.

Reference anchor: `bpy.types.ViewLayer.use_pass_cryptomatte_object`. ^rst-eb1d4dfd4e7332ac

**Object**
Render cryptomatte passes for isolating objects.

Reference anchor: `bpy.types.ViewLayer.use_pass_cryptomatte_material`. ^rst-c0cf5cd51afe6bde

**Material**
Render cryptomatte passes for isolating materials.

Reference anchor: `bpy.types.ViewLayer.use_pass_cryptomatte_asset`. ^rst-e65e1f22404d851a

**Asset**
Render cryptomatte passes for isolating groups of objects with
the same [parent](../../scene_layout/object/editing/parent.md).
This option is not related to Blender's
[asset](../../files/asset_libraries/introduction.md) feature.

Reference anchor: `bpy.types.ViewLayer.pass_cryptomatte_depth`. ^rst-94e9feee63dbffb5

**Levels**
The maximum number of objects to be distinguished per pixel.
The Render Layers node will output half this many Cryptomatte images,
named (for example) *CryptoObject00*, *CryptoObject01* and so on --
the reason being that one Cryptomatte image can reference two objects per pixel.

The first image references, for each pixel, the two objects that contribute
the most to that pixel's color. The next image references the next two objects,
and so on.

**See also**
[Cryptomatte Node](../../compositing/types/mask/cryptomatte.md)
Reference anchor: `bpy.ops.scene.view_layer_add_aov`. ^rst-e3d73c94bd1ab4c1

Reference anchor: `bpy.ops.scene.view_layer_remove_aov`. ^rst-78903c4466df3adb

Reference anchor: `bpy.types.AOV`. ^rst-7680261914fe1a37

## Shader AOV

Section anchor. ^rst-05f8f181527d211a

Shader AOVs (Arbitrary Output Variables) are custom render passes that can hold additional
information for use in compositing. Create a pass in the *Shader AOV* panel,
write to it from a material using the [AOV Output Node](../shader_nodes/output/aov.md),
and finally read from it in the Compositor using the socket on the Render Layers node.

Reference anchor: `bpy.types.ViewLayer.active_aov_index`. ^rst-0f79430892c1cf6f

**Name**
The name of the render pass. Used in both the AOV Output node and the
Render Layers node. The name can be anything as long as it doesn't conflict
with other (enabled) passes.

Reference anchor: `bpy.types.AOV.type`. ^rst-f8c7dc4a06cab404

**Data Type**
The type of data that the render pass stores per pixel.
Use *Color* to store a color, normal, or other type of vector.
Use *Value* to store a single number.

Reference anchor: `bpy.ops.scene.view_layer_add_lightgroup`. ^rst-a3ea7ef4c1919fa2

Reference anchor: `bpy.ops.scene.view_layer_remove_lightgroup`. ^rst-5ed6e9bb1e1e58f0

## Light Groups

Section anchor. ^rst-375aa7eaf1bb6ae5

**Cycles only**

A Light Group provides a limited *Combined* render pass where the scene is only illuminated by
certain lights. Multiple such passes can then be combined in compositing to construct a full render
with all the lights. The most straightforward way is to simply *Add* them together using
the [Mix Color](../../compositing/types/color/mix_color.md), but by making more complex combinations,
it's possible to change the color and intensity of individual lights without having to re-render.

To assign a Light object to a new or existing Light Group, use the panel
**Object → Shading → Light Group** ([details](../cycles/object_settings/object_data.md#^rst-d830aa4069c237b5)).

To assign the World background to a Light Group, use the panel
**World → Settings → Light Group** ([details](../cycles/world_settings.md#^rst-732bf19e66a6876b)).

Reference anchor: `bpy.types.ViewLayer.active_lightgroup_index`. ^rst-13308798add2079d

**Name**
The name of the light group.

### Light Group Sync

Section anchor. ^rst-f23bb0643da31ae7

These operators are available from the [icon omitted: downarrow_hlt] button to the right of the
Light Group list.

Reference anchor: `bpy.ops.scene.view_layer_add_used_lightgroups`. ^rst-d6c9237d32943073

**Add Used Lightgroups**
Create Light Groups for any lights that reference a non-existing one.

Reference anchor: `bpy.ops.scene.view_layer_remove_unused_lightgroups`. ^rst-afbbb11bca66e399

**Remove Unused Lightgroups**
Delete any Light Groups that are not referenced by any lights.

## Combining

Section anchor. ^rst-f4cff53d8b8f7c3a

### Cycles

Section anchor. ^rst-d4197521f908ada1

The different render passes can be combined to produce the final image as follows:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_layers_passes_combine.svg).
### EEVEE

Section anchor. ^rst-3065b0bbb0048696

The passes can be combined to produce the final image as follows:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_layers_passes_eevee-combine.svg).
## EEVEE Limitations

Section anchor. ^rst-72cf51b2b2b363e0

- [bpy.types.CameraDOFSettings](../cameras.md#^rst-b69496438c7cbeaf) and [Motion Blur](../eevee/render_settings/motion_blur.md)
are not rendered in passes other than *Combined*.
They can be emulated in the Compositor using the [Defocus Node](../../compositing/types/filter/blur/defocus.md)
and the [Vector Blur Node](../../compositing/types/filter/blur/vector_blur.md).
- Transparent materials that have their [bpy.types.Material.surface_render_method](../eevee/material_settings.md#^rst-0f2f1a57481d8afb)
set to *Blended* are not rendered in passes other than *Combined* and *Transparent*.
Use the *Dithered* method instead.
- The [Shader To RGB Node](../shader_nodes/color/shader_to_rgb.md) only works correctly
in the *Combined* pass as EEVEE excludes parts of the BSDF equation.
- There is a maximum of 16 *Color* and 16 *Value* AOVs (custom render passes).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/layers/passes.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/layers/passes.html)
