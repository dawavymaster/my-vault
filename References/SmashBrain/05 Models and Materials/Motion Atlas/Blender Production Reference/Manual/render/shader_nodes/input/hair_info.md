---
title: "Curves Info Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/input/hair_info.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/hair_info.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/hair_info.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeHairInfo`. ^rst-929e31ea0d112a6e

# Curves Info Node

Section anchor. ^rst-02861c9ff756eeaa

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeHairInfo.webp).
> Figure option: :align: right
> Figure option: :alt: Curves Info Node.
The *Curves Info* node gives access to [Hair](../../../physics/particles/hair/index.md) information.

## Inputs

Section anchor. ^rst-17811d4e6e40dd4f

This node has no inputs.

## Properties

Section anchor. ^rst-c32992d1d0b667b0

This node has no properties.

## Outputs

Section anchor. ^rst-32b9987fab84dd56

**Is Strand**
Outputs 1 when the shader is acting on a strand, otherwise 0.
**Intercept**
The point along the strand where the ray hits the strand (1 at the tip and 0 at the root).
**Length**
The total measurement from the root to the tip of the strand,
interpreted as a grayscale value from 0 to infinity.
**Thickness**
The thickness of the strand at the point where the ray hits the strand.
**Tangent Normal**
Tangent normal of the strand.
**Random**
A random per-curve value in the range from 0 to 1.
It can for example be used in combination with a color ramp, to randomize the curve's color.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/hair_info.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/input/hair_info.html)
