---
title: "Volume Info Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/input/volume_info.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/volume_info.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/volume_info.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeVolumeInfo`. ^rst-7d3fe36dbe5ac76f

# Volume Info Node

Section anchor. ^rst-97956d7848e95e85

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeVolumeInfo.webp).
> Figure option: :align: right
> Figure option: :alt: Volume Info Node.
The *Volume Info* node provides information about *Smoke Domains*.

## Inputs

Section anchor. ^rst-17811d4e6e40dd4f

This node has no inputs.

## Properties

Section anchor. ^rst-c32992d1d0b667b0

This node has no properties.

## Outputs

Section anchor. ^rst-32b9987fab84dd56

**Color**
Gives the color of the smoke inside the [Fluid Domain](../../../physics/fluid/type/domain/index.md).
The color and vector outputs are the same. The Factor output is an average of the channels.
**Density**
Gives a scalar defining the density of any smoke inside
the [Fluid Domain](../../../physics/fluid/type/domain/index.md).
**Flame**
Gives a scalar defining the density of any fire inside
the [Fluid Domain](../../../physics/fluid/type/domain/index.md).
All three outputs are the same.
**Temperature**
Gives a scalar defining the temperature of the volume. Values in the range 0 - 1 map to 0 - 1000 kelvin.
This may be used to render physically-based fire with the Blackbody or Principled Volume shaders.
All three outputs are the same.

## Example

Section anchor. ^rst-50dd798809b1fa7e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_input_volume-info_example.jpg).
Smoke density.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_input_volume-info_example-fire.jpg).
Computing the color of fire using the *Blackbody* node.
Since the *Blackbody* node expects its input in Kelvin,
the temperature output has to be remapped first.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/volume_info.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/input/volume_info.html)
