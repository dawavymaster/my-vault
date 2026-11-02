---
title: "Refraction BSDF"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/shader/refraction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/refraction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/refraction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeBsdfRefraction`. ^rst-f0a813d424bfc358

# Refraction BSDF

Section anchor. ^rst-edd52e8808b94a60

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeBsdfRefraction.webp).
> Figure option: :align: right
> Figure option: :alt: Refraction BSDF node.
The *Refraction* BSDF (Bidirectional Scattering Distribution Function)
is used to add glossy refraction with sharp or microfacet distribution,
used for materials that transmit light. For best results this node should be considered as
a building block and not be used on its own,
but rather mixed with a glossy node using a Fresnel factor.
Otherwise it will give quite dark results at the edges for glossy refraction.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Color**
Color of the surface, or physically speaking, the probability that light is refracted for each wavelength.
**Roughness**
Influences sharpness of the refraction; perfectly sharp at 0.0 and smoother with higher values.
**Normal**
Normal used for shading; if nothing is connected the default shading normal is used.

## Properties

Section anchor. ^rst-cc94cb0e8a22d7be

**Distribution**
Microfacet distribution to use.

- :GGX: GGX microfacet distribution.
- :Beckmann: **Cycles Only**
Beckmann microfacet distribution.

## Outputs

Section anchor. ^rst-6f890506f1209385

**BSDF**
Standard shader output.

## Examples

Section anchor. ^rst-9ca2b53c094d09d4

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_refraction_example.jpg).
Refraction Shader.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/refraction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/shader/refraction.html)
