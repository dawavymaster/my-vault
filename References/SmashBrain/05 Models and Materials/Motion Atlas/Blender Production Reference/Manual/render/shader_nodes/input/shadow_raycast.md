---
title: "Shadow Raycast Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/input/shadow_raycast.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/shadow_raycast.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/shadow_raycast.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeShadowRaycast`. ^rst-f726b73741357c34

# Shadow Raycast Node

Section anchor. ^rst-bab0eddc27e410d1

**EEVEE Only**

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeShadowRaycast.webp).
> Figure option: :align: right
> Figure option: :alt: Shadow Raycast Node.
The *Shadow Raycast* node provides a shadow mask for the light source currently being evaluated.

**Note**
This node must be used alongside [Light Accumulation](../shader/light_accumulation.md#^rst-c030867673522fd7).

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Position**
Evaluation position. Defaults to the shading surface position.
If a custom position offsets the evaluation point beyond the object's bounding box,
the material's [Max Distance](../../eevee/material_settings.md#^rst-fa3d2851a72cd78a) setting must be
increased accordingly to prevent missing shadows artifacts.
**Softness**
Shadow softness scaling factor. A value of 0.0 forces sharp shadows regardless of the light size,
while 1.0 matches the physically correct shadow penumbra size.

## Properties

Section anchor. ^rst-37ac7d40257a701c

This node has no properties.

## Outputs

Section anchor. ^rst-cbd295bca3cd25dc

**Color**
The calculated shadow mask (a grayscale color value where 1.0 represents unoccluded light and 0.0
represents fully occluded shadow).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/shadow_raycast.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/input/shadow_raycast.html)
