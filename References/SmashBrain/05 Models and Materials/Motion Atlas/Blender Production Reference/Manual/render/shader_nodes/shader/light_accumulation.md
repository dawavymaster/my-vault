---
title: "Light Accumulation"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/shader/light_accumulation.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/light_accumulation.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/light_accumulation.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeLightAccumulation`. ^rst-c030867673522fd7

# Light Accumulation

Section anchor. ^rst-2f60c5c98b83219c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeLightAccumulation.webp).
> Figure option: :align: right
> Figure option: :alt: Light Accumulation node.
**EEVEE Only**

The *Light Accumulation* node allows authoring how the Material reacts to Lights.
This can, for example, be used for toon and stylized shading, but also for complex physical effects like iridescence.

The Light inputs are evaluated once for each light affecting the surface point,
and scaled by their corresponding light [influence](../../eevee/light_settings.md#^rst-0e3d8a8b0866a696).
Each light contribution is calculated as:

| *(diffuse_light \* diffuse_color \* diffuse_influence) +*
| *(glossy_light \* glossy_color \* glossy_influence) +*
| *(transmission_light \* transmission_color \* transmission_influence)*

The final result is the sum of the calculated contributions from all the lights.
The accumulated result of each input is also made available in its corresponding
[Compositor Pass](../../layers/passes.md#^rst-c2a40b1dcd049226).

**Note**
*Material Lighting* nodes
([Light Evaluation](../input/light_evaluation.md#^rst-d2739738504ca8e1),
[Light Info](../input/light_info.md#^rst-82be1bdd1e8a336d),
[Shadow Raycast](../input/shadow_raycast.md#^rst-f726b73741357c34),
[Attribute (Light mode)](../input/attribute.md#^rst-480a82e4c69fb7ba), and
[Vector Transform (Light space)](../utilities/vector/transform.md#^rst-f7cba36bd313cd54))
must be part of the *Light Accumulation* input tree, so they are evaluated once for each light.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_light_accumulation_correct_example.webp).
> Figure option: :alt: Correct Light Accumulation setup.
Correct setup.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_light_accumulation_error_example.webp).
> Figure option: :alt: Light Accumulation setup error.
Setup error.

## Inputs

Section anchor. ^rst-fe531f993b85c875

**Diffuse Light**
Color of the diffuse light contribution.
**Diffuse Color**
Color tint to scale the diffuse light contribution (albedo / base color).

**Glossy Light**
Color of the glossy (specular) light contribution.
**Glossy Color**
Color tint to scale the glossy light contribution (specular tint).

**Transmission Light**
Color of the transmission light contribution.
**Transmission Color**
Color tint to scale the transmission light contribution (transmission tint).

## Properties

Section anchor. ^rst-54bb96a665266fc9

This node has no properties.

## Outputs

Section anchor. ^rst-91f4bf2ca68486f1

**Shader**
The accumulated result of all the lights.

## Examples

Section anchor. ^rst-178638f0c782fca3

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_light_accumulation_example.webp).
> Figure option: :alt: Diffuse Halftone Toon Shader.
Diffuse Halftone Toon Shader.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_light_accumulation_example_nodes.webp).
> Figure option: :alt: Diffuse Halftone Toon Shader Nodes.
Diffuse Halftone Toon Shader setup.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/light_accumulation.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/shader/light_accumulation.html)
