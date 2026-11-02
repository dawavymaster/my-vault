---
title: "Emission"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/shader/emission.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/emission.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/emission.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeEmission`. ^rst-a3d793eab1deb25a

# Emission

Section anchor. ^rst-a534af936624500b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeEmission.webp).
> Figure option: :align: right
> Figure option: :alt: Emission Shader node.
The *Emission* node is used to add Lambertian emission shader.
This can for example, be used for material and light surface outputs.

Light strength for point, spot and area lights is specified in Watts.

Sun lights are specified in Watts/m\ <sup>2</sup>, which require much smaller values like 1 W/m\ <sup>2</sup>.
This can be confusing, but specifying strength in Watts would not have been convenient;
the real sun for example has strength 384.6×10\ <sup>24</sup>\ W.
Emission shaders on meshes are also in Watts/m\ <sup>2</sup>.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Color**
Color of the emitted light.
**Strength**
Strength of the emitted light. For point and area lights, the unit is Watts.
For materials, a value of 1.0 will ensure that the object in the image has
the exact same color as the Color input, i.e. make it 'shadeless'.

## Properties

Section anchor. ^rst-fe07e2dbda87b713

This node has no properties.

## Outputs

Section anchor. ^rst-0a9edfd3162e9a80

**Emission**
The Emission shader output can both be plugged into the *Surface Input* as well as
the *Volume Input* of the [Material Output](../output/material.md) node.

## Examples

Section anchor. ^rst-e2adfcb6fa45159d

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_emission_example.jpg).
Emission shader, with strength at 1.0.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_emission_example-bright.jpg).
Emission shader, with strength at 3.0.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/emission.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/shader/emission.html)
