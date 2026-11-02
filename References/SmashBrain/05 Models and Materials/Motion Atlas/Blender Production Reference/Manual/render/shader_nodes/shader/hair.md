---
title: "Hair BSDF"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/shader/hair.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/hair.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/hair.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeBsdfHair`. ^rst-5f918ad2a389ff7a

# Hair BSDF

Section anchor. ^rst-53734c0df6a894e0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeBsdfHair.webp).
> Figure option: :align: right
> Figure option: :alt: Hair BSDF node.
**Cycles Only**

The *Hair* BSDF (Bidirectional Scattering Distribution Function)
node is used to add shading for [Hair](../../../physics/particles/hair/index.md).

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Color**
Color of the hair.
**Offset**
Controls the way the light is rotated (angular shift) for the reflection/transmission.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_hair_reflect-offset.png).
> Figure option: :align: center
Reflection Offset.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_hair_trans-offset.png).
> Figure option: :align: center
Transmission Offset.

**Roughness U/V**
Controls the roughness in the direction light is skewed, and perpendicular to it.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_hair_reflect-roughness-uv.png).
Roughness when using the Reflection Component.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_hair_trans-roughness-uv.png).
Roughness when using the Transmission Component.

**Tangent**
Input tangent.

## Properties

Section anchor. ^rst-d15a166b988d79bc

**Component**
There are two components that can be used to control the look of the hair.
Usually you are going to want each of these and use a [Mix Node](mix.md).

- :Reflection: The light that bounces off the surface of the hair.
- :Transmission: The light that passes through the hair and exits on the other side.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_hair_mix-node.png).
> Figure option: :align: center
With Mix node: 0 is full Reflection, 1 is full Transmission.

## Outputs

Section anchor. ^rst-557910e2a907e745

**BSDF**
Standard shader output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/hair.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/shader/hair.html)
