---
title: "Toon BSDF"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/shader/toon.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/toon.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/toon.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeBsdfToon`. ^rst-d6e1fdc2e501b3fc

# Toon BSDF

Section anchor. ^rst-8a3d859945484c19

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeBsdfToon.webp).
> Figure option: :align: right
> Figure option: :alt: Toon BSDF node.
**Cycles Only**

The *Toon* BSDF (Bidirectional Scattering Distribution Function)
is used to create *Diffuse* and *Glossy* materials with cartoon light effects.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Color**
Color of the surface, or physically speaking, the probability that light is reflected for each wavelength.
**Size**
Parameter between 0.0 and 1.0 that gives an angle of reflection between 0° and 90°.
**Smooth**
This value specifies an angle over which a smooth transition from full to no reflection happens.
**Normal**
Normal used for shading; if nothing is connected the default shading normal is used.

## Properties

Section anchor. ^rst-cc94cb0e8a22d7be

**Component**
The material component to base the toon effect.

- :Diffuse: Use shading based on the Diffuse BSDF.
- :Glossy: Use shading based on the Glossy BSDF for specular reflection.

## Outputs

Section anchor. ^rst-e1c65d5e7fad5950

**BSDF**
Standard shader output.

## Examples

Section anchor. ^rst-e2adfcb6fa45159d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_toon_example.jpg).
Example of Toon Shader.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/toon.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/shader/toon.html)
