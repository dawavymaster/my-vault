---
title: "Shader To RGB Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/color/shader_to_rgb.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/color/shader_to_rgb.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/color/shader_to_rgb.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeShaderToRGB`. ^rst-faa022c4a1729b36

# Shader To RGB Node

Section anchor. ^rst-1fab63cd98b52692

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeShaderToRGB.webp).
> Figure option: :align: right
> Figure option: :alt: Shader to RGB.
**EEVEE Only**

The Shader to RGB node is typically used for non-photorealistic rendering,
to apply additional effects on the output of BSDFs.
For example, a color ramp on the output of a diffuse BSDF can be used to create a flexible toon shader.

Using this conversion breaks the PBR (Physically Based Rendering) pipeline and
thus makes the result unpredictable when used in combination with effects such as
ambient occlusion, contact shadows, soft shadows and screen space refraction.

Some effects require multiple samples to converge, and applying arbitrary changes to
noisy input may not convert to a smooth result.

**Warning**
If a Shader to RGB node is used, any upstream BSDF will be invisible to the following effects:

- Screen Space Reflection
- Subsurface Scattering
- Alpha Clip and Alpha Hashed blend modes

Shader to RGB node doesn't give expected results in render passes.

## Inputs

Section anchor. ^rst-3abad8c0b7141b5b

**Shader**
Any shader such as a BSDF or Emission node can be linked here.

## Properties

Section anchor. ^rst-2dfeacc64da3dc7f

This node has no properties.

## Outputs

Section anchor. ^rst-dd8fb767d710e375

**Color**
Surface color computed from BSDFs and lighting.
**Alpha**
Alpha transparency from any Transparent BSDFs in the input.

## Examples

Section anchor. ^rst-a539036e586b7038

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_converter_shader-to-rgb_example.jpg).
Simple toon shading with Shader to RGB and Freestyle.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/color/shader_to_rgb.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/color/shader_to_rgb.html)
