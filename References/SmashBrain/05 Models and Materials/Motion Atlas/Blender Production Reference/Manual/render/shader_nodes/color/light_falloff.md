---
title: "Light Falloff Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/color/light_falloff.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/color/light_falloff.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/color/light_falloff.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeLightFalloff`. ^rst-7af10fb5af570eea

# Light Falloff Node

Section anchor. ^rst-b776e655cff7e378

**Cycles Only**

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeLightFalloff.webp).
> Figure option: :align: right
> Figure option: :alt: Light Falloff Node.
The *Light Falloff* node allows you to manipulate how light intensity decreases over distance.
In reality light will always fall off quadratically; however,
it can be useful to manipulate as a non-physically-based lighting trick.
Note that using Linear or Constant falloff may cause more light to be introduced with every global
illumination bounce, making the resulting image extremely bright if many bounces are used.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Strength**
Light strength before applying falloff modification.
**Smooth**
Smooth intensity of light near light sources. This can avoid harsh highlights,
and reduce global illumination noise. 0.0 corresponds to no smoothing; higher values smooth more.
The maximum light strength will be strength/smooth.

## Properties

Section anchor. ^rst-37ac7d40257a701c

This node has no properties.

## Outputs

Section anchor. ^rst-cbd295bca3cd25dc

**Quadratic**
Quadratic light falloff; this will leave strength unmodified if smooth is 0.0 and corresponds to reality.
**Linear**
Linear light falloff, giving a slower decrease in intensity over distance.
**Constant**
Constant light falloff, where the distance to the light has no influence on its intensity.

## Examples

Section anchor. ^rst-9ca2b53c094d09d4

Todo <2.8 add.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/color/light_falloff.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/color/light_falloff.html)
