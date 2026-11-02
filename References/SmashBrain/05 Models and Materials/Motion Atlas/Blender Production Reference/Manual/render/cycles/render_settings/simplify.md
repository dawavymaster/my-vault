---
title: "Simplify"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/cycles/render_settings/simplify.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/simplify.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/simplify.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.RenderSettings.use_simplify`. ^rst-1f2fc9bcfaf9d75e

# Simplify

Section anchor. ^rst-fcebce3867b3fa43

**UI reference**
:Menu:      **Render → Simplify**
### Common Settings
Reference anchor: `bpy.types.RenderSettings.simplify_subdivision`. ^rst-8559d6c9ca1e12dd

**Max Subdivision**
Maximum number of subdivision by the Subdivision Surface modifiers.

Reference anchor: `bpy.types.RenderSettings.simplify_child_particles`. ^rst-485bad8eb5ecda3c

**Child Particles**
Show only a subset of all child hairs and particles.

Reference anchor: `bpy.types.CyclesRenderSettings.texture_resolution`. ^rst-c85c0eddf2397ab6

**Texture Resolution**
Scale down image textures to reduce memory usage.

With the [Texture Cache](performance.md#^rst-0160f424f26fa947)
and viewport rendering of complex scenes, a lower resolution can help ensure
all textures fit in memory for interactive updates.

Reference anchor: `bpy.types.CyclesRenderSettings.texture_limit`. ^rst-61257ce9db75b9b0

**Texture Size Limit**
Automatically scales textures down so that they are no larger than the values chosen.
This can help reduce computer memory resources when rendering large scenes with huge textures.

## Viewport

Section anchor. ^rst-0772552015168090

See Common Settings above.

Reference anchor: `bpy.types.RenderSettings.simplify_volumes`. ^rst-0d765807d5cbd6c5

**Volume Resolution**
Resolution percentage of [volume objects](../../../modeling/volumes/index.md) in the viewport.
This mostly affects memory usage rather than computation times.

Reference anchor: `bpy.types.RenderSettings.use_simplify_normals`. ^rst-b19892d3b922c484

**Normals**
Skip computing [custom normals](../../../modeling/meshes/structure.md#^rst-16b24155fe7ed35b)
and face corner normals for displaying meshes in the viewport.

## Render

Section anchor. ^rst-914189daba46d4ad

See Common Settings above.

Reference anchor: `render-cycles-settings-scene-simplify-culling`. ^rst-f10c80b6a628c199

## Culling

Section anchor. ^rst-a73082083327dcc0

Reference anchor: `bpy.types.CyclesRenderSettings.camera_cull_margin`. ^rst-3848c00f532dca2c

Reference anchor: `bpy.types.CyclesRenderSettings.use_camera_cull`. ^rst-6bba0605a24724a7

**Camera Cull**
Automatically culls objects based on the camera frustum defined by the *Margin*.

Reference anchor: `bpy.types.CyclesRenderSettings.distance_cull_margin`. ^rst-e514421cf598bad2

Reference anchor: `bpy.types.CyclesRenderSettings.use_distance_cull`. ^rst-778d60a6c39d6083

**Distance Cull**
Automatically culls objects based on their distance from the active camera.
This is set via the *Distance* property.

## Grease Pencil

Section anchor. ^rst-0003a88b694dd4a6

Reference anchor: `bpy.types.RenderSettings.simplify_gpencil_onplay`. ^rst-72c8029917a236b2

**Playback Only**
Activates the simplification process only during animation playback.

Reference anchor: `bpy.types.RenderSettings.simplify_gpencil_view_fill`. ^rst-32b9459efc533294

**Fill**
Shows the fill component in Grease Pencil materials.

Reference anchor: `bpy.types.RenderSettings.simplify_gpencil_modifier`. ^rst-c2a122059988cb06

**Modifiers**
Shows Grease Pencil [modifiers](../../../grease_pencil/modifiers/index.md).

Reference anchor: `bpy.types.RenderSettings.simplify_gpencil_shader_fx`. ^rst-7dd5f93d6e928f7d

**Shader Effects**
Shows Grease Pencil [visual effects](../../../grease_pencil/modifiers/index.md).

Reference anchor: `bpy.types.RenderSettings.simplify_gpencil_tint`. ^rst-d96bbd7e1b46352f

**Layer Tinting**
Shows layers tint overrides.

Reference anchor: `bpy.types.RenderSettings.simplify_gpencil_antialiasing`. ^rst-aaa1b8b43e196c54

**Anti-Aliasing**
Use [Anti-Aliasing](../../../glossary/index.md#^rst-405bd1c1aae40c90) to smooth stroke edges. The amount of anti-aliasing can be adjusted by
the [SMAA Threshold](grease_pencil.md#^rst-168bb4ad6158f749).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/simplify.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/cycles/render_settings/simplify.html)
