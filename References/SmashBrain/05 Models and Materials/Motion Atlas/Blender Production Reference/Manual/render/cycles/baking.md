---
title: "Render Baking"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/cycles/baking.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/baking.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/baking.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.BakeSettings`. ^rst-31fa93c87f99e42f

# Render Baking

Section anchor. ^rst-b110fa74fccdc692

Cycles shaders and lighting can be baked to image textures.
This has a few different purposes, most commonly:

- Baking textures like base color or normal maps for export to game engines.
- Baking ambient occlusion or procedural textures,
as a base for texture painting or further edits.
- Creating light maps to provide global illumination or speed up rendering in games.

## Setup

Section anchor. ^rst-f5a078e5d081bb3a

Baking requires a mesh to have a UV map, and either a Color Attribute
or an Image Texture node with an image to be baked to.
The [Active](../../glossary/index.md#^rst-ba5d4c21c3e5957a) [Image Texture](../shader_nodes/textures/image.md)
node or [Color Attribute](../../sculpt_paint/vertex_paint/index.md) is used as the baking target.

Use Render Bake in intensive light/shadow solutions,
such as AO or soft shadows from area lights. If you bake AO for the main objects,
you will not have to enable it for the full render, saving render time.
Cycles uses the render settings (samples, bounces, ...) for baking.
This way the quality of the baked textures should match the result you get from the rendered scene.

## Settings

Section anchor. ^rst-c73d6bffcc9e58e9

**UI reference**
:Panel:     **Render → Bake**
Reference anchor: `bpy.ops.object.bake`. ^rst-75115610069382a8

**Bake**
Executes the bake operation using the current settings.

Reference anchor: `bpy.types.RenderSettings.use_bake_multires`. ^rst-c048bb7eddba527e

**Bake from Multires**
Bakes a *Normal* or *Displacement* map directly from a mesh that has a
[Multiresolution Modifier](../../modeling/modifiers/generate/multiresolution.md).

This method compares two resolution levels of the modifier:

  - *Viewport Levels* Used as the *low-resolution* base mesh.
  - *Render Levels* Used as the *high-resolution* detailed mesh.

The resulting bake represents the difference between these two levels, allowing detailed sculpted
information to be captured as a texture map.

Reference anchor: `bpy.types.BakeSettings.type`. ^rst-460dc14536c12e03

**Bake Type**
Determines what kind of surface information is extracted from the Multiresolution modifier.
See [multrires-bake-types](../../modeling/modifiers/generate/multiresolution.md#^rst-10256d9c4e69a572) for more information.

**:Normals:**
Bakes surface normal direction differences between the two levels.
**:Displacement:**
Bakes height differences as a grayscale displacement map.
**:Vector Displacement:**
Bakes full 3D positional offsets as a vector displacement map.

Reference anchor: `bpy.types.CyclesRenderSettings.bake_type`. ^rst-983321eaa5651fc3

**Bake Type**
Type of pass to bake.

**:Combined:**
Bakes all materials, textures, and lighting except specularity.
The passes that contribute to the combined pass can be toggled individually to form the final map.
**:Ambient Occlusion:**
Bakes ambient occlusion as specified in the World panels. Ignores all lights in the scene.
**:Shadow:**
Bakes shadows and lighting.
**:Position:**
Bakes world-space position data into RGB channels.
Each pixel encodes the XYZ position of the surface point in the scene, relative to the scene origin.
**:Normal:**
Bakes normals to an RGB image.
**:UV:**
Mapped UV coordinates, used to represent where on a mesh a texture gets mapped to.
This is represented through the red and green channels of the image,
the blue channel is encoded with a constant value of 1 but does not hold any information.
**:Roughness:**
Bakes the roughness pass of a material.
**:Emit:**
Bakes Emission, or the Glow color of a material.
**:Environment:**
Bakes the environment (i.e. the world surface shader defined for the scene) onto
the selected object(s) as seen by rays cast from the world origin.
**:Diffuse:**
Bakes the diffuse pass of a material.
**:Glossy:**
Bakes the glossiness pass of a material.
**:Transmission:**
Bakes the transmission pass of a material.

Reference anchor: `bpy.types.BakeSettings.view_from`. ^rst-3f3ef1e88320742b

**View From**
Source of reflection ray directions.

- :Above Surface: Cast rays from above the surface.
- :Active Camera: Use the active camera's position to cast rays.

### Influence

Section anchor. ^rst-f99d468812d2d87e

### Combined
Reference anchor: `bpy.types.BakeSettings.use_pass_direct`. ^rst-214ff0e6d4326dbc

**Lighting**
**Direct**
Add direct lighting contribution.

Reference anchor: `bpy.types.BakeSettings.use_pass_indirect`. ^rst-80613d2559ab695d

**Indirect**
Add indirect lighting contribution.

**Contributions**
Reference anchor: `py.types.BakeSettings.use_pass_diffuse`. ^rst-1fa6fd486ead6dc9

**Diffuse**
Add diffuse contribution.

Reference anchor: `bpy.types.BakeSettings.use_pass_glossy`. ^rst-e8139343d0b27a5f

**Glossy**
Add glossy contribution.

Reference anchor: `bpy.types.BakeSettings.use_pass_transmission`. ^rst-08dcc5c5c81b6a9e

**Transmission**
Add transmission contribution.

Reference anchor: `bpy.types.BakeSettings.use_pass_emit`. ^rst-03cc62cbe8ad81d3

**Emit**
Add emission contribution.

### Diffuse, Glossy, Transmission
**Contributions**
**Direct**
See [above](baking.md#^rst-214ff0e6d4326dbc).
**Indirect**
See [above](baking.md#^rst-80613d2559ab695d).

Reference anchor: `bpy.types.BakeSettings.use_pass_color`. ^rst-68512f6be5f90a8f

**Color**
Colorize the pass.

    - If only *Color* is selected you get the pass color,
which is a property of the surface and independent of sampling refinement.
    - If *Color* is not selected, you get the direct and/or indirect contributions in gray-scale.
    - If *Color* and either *Direct* or *Indirect* are selected,
you get the direct and/or indirect contributions colored.

### Normal
Reference anchor: `bpy.types.BakeSettings.normal_space`. ^rst-723a27f3043e072e

**Space**
Normals can be baked in different spaces:

For materials, the same spaces can be chosen in the image texture options
next to the existing *Normal Map* setting. For correct results,
the setting here should match the setting used for baking.

**:Object:**
Normals in object coordinates, independent of object transformation, but dependent on deformation.
**:Tangent:**
Normals in tangent space coordinates, independent of object transformation and deformation.
This is the default, and the right choice in most cases, since then the normal map can be used for
animated objects too.

Reference anchor: `bpy.types.BakeSettings.normal_r`. ^rst-f6d1ae6a6d3a680f

Reference anchor: `bpy.types.BakeSettings.normal_g`. ^rst-b56d0cf6b53fc1ca

Reference anchor: `bpy.types.BakeSettings.normal_b`. ^rst-9fe091344717286e

**Swizzle R, G, B**
Axis to bake into the red, green and blue channel.

Reference anchor: `bpy.types.BakeSettings.use_selected_to_active`. ^rst-d39085eb2e869807

### Selected to Active

Section anchor. ^rst-14535fba0d461c0d

Bake shading on the surface of selected objects to the active object.
The rays are cast from the low-poly object inwards towards the high-poly object.
If the high-poly object is not entirely involved by the low-poly object, you can tweak the rays start point with
*Max Ray Distance* or *Extrusion* (depending on whether or not you are using cage).
For even more control you can use a *Cage Object*.

**Note**
There is a CPU fixed memory footprint for every object used to bake from.
In order to avoid crashes due to lack of memory, the high-poly objects can be joined before the baking process.

Reference anchor: `bpy.types.BakeSettings.use_cage`. ^rst-ce7a9addfe03559d

**Cage**
Cast rays to active object from a cage.
A cage is a ballooned-out version of the low-poly mesh created either automatically
(by adjusting the ray distance) or manually (by specifying an object to use).
When not using a cage the rays will conform to the mesh normals. This produces glitches on the edges,
but it is a preferable method when baking into planes to avoid the need of adding extra loops around the edges.

Reference anchor: `bpy.types.BakeSettings.cage_object`. ^rst-4cee066d6db5a14e

**Cage Object**
Object to use as cage instead of calculating the cage from the active object with the *Cage Extrusion*.

Reference anchor: `bpy.types.BakeSettings.cage_extrusion`. ^rst-10c92bc127046f79

**Cage Extrusion**
Distance to use for the inward ray cast when using *Selected to Active* and *Cage*.
The inward rays are cast from a version of the active object with disabled Edge Split Modifiers.
Hard splits (e.g. when the Edge Split Modifier is applied) should be avoided because they will lead to non-smooth
normals around the edges.

**Note**
When the base mesh extruded does not give good results,
you can create a copy of the base mesh and modify it to use as a *Cage*.
Both meshes need to have the same [Topology](../../glossary/index.md#^rst-a13647197eb7cb70) (number of faces and face order).

Reference anchor: `bpy.types.BakeSettings.max_ray_distance`. ^rst-8f2ed3a8bcc9f375

**Max Ray Distance**
Distance to use for the inward ray cast when using *Selected to Active*.
Ray distance is only available when not using *Cage*.

### Output

Section anchor. ^rst-1c2b91a28ba8a6db

Reference anchor: `bpy.types.BakeSettings.target`. ^rst-8e3172f947cdd420

**Target**
Where to output the baked map.

**:Image Textures:**
Bake to the image data-block associated with the active and selected
[Image Texture](../shader_nodes/textures/image.md) node. If a material does not contain an active and
selected image texture node, nothing will be baked for this material.

Reference anchor: `bpy.types.BakeSettings.use_clear`. ^rst-e043fb877e3f5e5e

**Clear Image**
If selected, clears the image before baking render.

**:Active Color Attribute:**
Bake to the [Active](../../glossary/index.md#^rst-ba5d4c21c3e5957a) [Color Attributes](../../sculpt_paint/vertex_paint/index.md) layer on the active mesh.
Note, the active object must be a mesh as other object types do not have Color Attributes.

### Margin

Section anchor. ^rst-0cbf0a8c530bd9f7

When baking to images, by default a margin is generated around UV "islands".
This is important to avoid discontinuities at UV seams, due to texture filtering and mip-mapping.

Reference anchor: `bpy.types.BakeSettings.margin_type`. ^rst-f8f482ef843cfaed

**Type**
Method to generate the margin.

**:Extend:**
Extend border pixels outwards.

**:Adjacent Faces:**
Fill margin using pixels from adjacent faces across UV seams.

Reference anchor: `bpy.types.BakeSettings.margin`. ^rst-1b76614d06573197

**Size**
Size of the margin in pixels.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/baking.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/cycles/baking.html)
