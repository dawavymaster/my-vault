---
title: "Light Evaluation Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/input/light_evaluation.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/light_evaluation.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/light_evaluation.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeLightEvaluation`. ^rst-d2739738504ca8e1

# Light Evaluation Node

Section anchor. ^rst-3848661ba9dcfade

**EEVEE Only**

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeLightEvaluation.webp).
> Figure option: :align: right
> Figure option: :alt: Light Evaluation Node.
The *Light Evaluation* node computes shading reflection factors, direction, distance,
and attenuation masks for the light source currently being evaluated.

**Note**
This node must be used alongside [Light Accumulation](../shader/light_accumulation.md#^rst-c030867673522fd7).

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Position**
Evaluation position. Defaults to the shading surface position.
**Normal**
Evaluation normal. Defaults to the geometry shading normal.
**Roughness**
Surface roughness value. Used to compute the *Factor* output when *Mode* is set to *Glossy*.

## Properties

Section anchor. ^rst-cc94cb0e8a22d7be

**Mode**
Selects the shading model used to compute the *Factor* output (e.g. *Diffuse* or *Glossy*).

## Outputs

Section anchor. ^rst-20bbde20235969a4

**Factor**
Calculated shading reflection factor (diffuse or glossy depending on *Mode*), scaled by PI.

**Mask**
| *Point & Area lights:* Smooth cutoff mask applied at the light boundary distance.
| *Spot lights:* Cutoff mask combined with spot cone angular attenuation.
| *Sun lights:* 1.0 (sun lights do not attenuate by distance or cone angle).

**Direction**
| *Point, Spot & Area lights:* Normalized unit vector pointing from the evaluation position toward the light position.
| *Sun lights:* Reverse direction vector of the sun light rays (`Sun direction * -1.0`).

**Distance**
| *Point, Spot & Area lights:* Distance from the evaluation position to the light position.
| *Sun lights:* 1.0.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/light_evaluation.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/input/light_evaluation.html)
