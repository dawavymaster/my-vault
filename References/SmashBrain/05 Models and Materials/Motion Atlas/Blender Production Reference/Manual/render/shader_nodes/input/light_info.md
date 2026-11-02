---
title: "Light Info Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/input/light_info.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/light_info.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/light_info.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeLightInfo`. ^rst-82be1bdd1e8a336d

# Light Info Node

Section anchor. ^rst-5802d4bb1aa6ef61

**EEVEE Only**

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeLightInfo.webp).
> Figure option: :align: right
> Figure option: :alt: Light Info Node.
The *Light Info* node outputs basic properties (color, power,
and position) of the light source currently being evaluated.

**Note**
This node must be used alongside [Light Accumulation](../shader/light_accumulation.md#^rst-c030867673522fd7).

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

This node has no inputs.

## Properties

Section anchor. ^rst-ce94b80f3fc45034

This node has no properties.

## Outputs

Section anchor. ^rst-e06a9937a4631baf

**Color**
The color of the evaluated light source, matching the *Color* setting in **Properties → Light**.
**Power**
The radiant intensity of the evaluated light source, divided by PI.
**Position**
The world-space position of the evaluated light source.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/light_info.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/input/light_info.html)
