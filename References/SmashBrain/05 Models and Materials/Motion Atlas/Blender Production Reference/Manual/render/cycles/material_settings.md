---
title: "Material Settings"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/cycles/material_settings.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/material_settings.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/material_settings.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.CyclesMaterialSettings`. ^rst-050a3cf6cbd68194

# Material Settings

Section anchor. ^rst-17f8deab11a6aa6b

**UI reference**
:Panel:     **Material → Settings** and **Shader Editor → Sidebar → Settings**
## Surface

Section anchor. ^rst-26281454e7ee032d

**Displacement**
Method used to perform [Displacement](../materials/components/displacement.md) on materials.

**:Displacement Only:**
Mesh vertices will be displaced before rendering, modifying the actual mesh.
This gives the best quality results, if the mesh is finely subdivided.
As a result, this method is also the most memory intensive.
**:Bump Only:**
When executing the surface shader, a modified surface normal is used instead of the true normal.
This is a less memory intensive alternative to actual displacement, but only an approximation.
Surface silhouettes will not be accurate and there will be no self-shadowing of the displacement.
**:Displacement and Bump:**
Both methods can be combined, to do displacement on a coarser mesh,
and use bump mapping for the final detail.

Reference anchor: `bpy.types.CyclesMaterialSettings.emission_sampling`. ^rst-cb489a97e4e60691

**Emission Sampling**
The method used for sampling the emissive component of the material.
This option will only have an influence if the material contains an emissive material node,
otherwise it will be ignored.

**:None:**
Do not use this surface as a light for sampling.
**:Auto:**
Automatically determine if the surface should be treated as a light for sampling based on
emission intensity.
**:Front:**
Treat only the front side of the surface as a light, useful for closed meshes whose interior
is not visible.
**:Back:**
Treat only the back side of the surface as a light for sampling.
**:Front and Back:**
Treat surface as a light for sampling, emitting from both the front and back side.

**Transparent Shadows**
Use transparent shadows if it contains a [Transparent BSDF](../shader_nodes/shader/transparent.md),
disabling will render faster but will not give accurate shadows.

Reference anchor: `bpy.types.CyclesMaterialSettings.use_bump_map_correction`. ^rst-85812b34c5e75cb5

**Bump Map Correction**
Applies corrections to solve shadow terminator artifacts caused by bump mapping.

## Volume

Section anchor. ^rst-22efa442ae9e0694

Reference anchor: `bpy.types.CyclesMaterialSettings.volume_sampling`. ^rst-7fd7f6cace5f1254

**Sampling Method**
- :Distance: For dense volumes lit from far away *Distance* sampling is usually more efficient.
- :Equiangular: If you have got a light inside or near the volume then *equiangular* sampling is better.
- :Multiple Importance: If you have a combination of both, then the multiple importance sampling will be better.

Reference anchor: `bpy.types.CyclesMaterialSettings.volume_interpolation`. ^rst-c711e2f1321e672c

**Interpolation**
Interpolation method to use for the volume objects and smoke simulation grids.

- :Linear: Simple interpolation which gives good results for thin volumes.
- :Cubic: Smoothed high-quality interpolation needed for more dense volumes, but slower.

Reference anchor: `bpy.types.CyclesMaterialSettings.volume_step_rate`. ^rst-6798a25b21ddc357

**Step Rate **Biased****
Adjust distance between volume shader samples for volume shaders.
This is typically used to reduce the step size for procedural shaders that add more detail
with procedural textures, when it is not captured by the default step size.
Only enabled when **Render → Volumes → Biased** is enabled.
See [Volume Render Settings](render_settings/volumes.md) for more information.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/material_settings.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/cycles/material_settings.html)
