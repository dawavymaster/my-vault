---
title: "Glossy BSDF"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/shader/glossy.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/glossy.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/glossy.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeBsdfAnisotropic`. ^rst-883d1a456a7d0d38

# Glossy BSDF

Section anchor. ^rst-1b923448db7ed9fa

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeBsdfAnisotropic.webp).
> Figure option: :align: right
> Figure option: :alt: Glossy BSDF node.
The *Glossy* BSDF (Bidirectional Scattering Distribution Function)
node is used to add reflection with microfacet distribution, used for materials such as metal or mirrors.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Color**
Color of the surface, or physically speaking, the probability that light is reflected for each wavelength.
**Roughness**
Sharpness of the reflection; perfectly sharp at 0.0 and smoother with higher values.
**Anisotropy **Cycles Only****
Controls the amount the reflection stretches the reflection along the surface of the material.
A value of 0.0 results in no anisotropic reflections.
Higher values give elongated highlights orthogonal to the tangent direction;
negative values give highlights shaped along the tangent direction.

This is a phenomenon known as "Anisotropic Reflections" which is often seen in metallic materials.
**Rotation**
Rotation of the anisotropic tangent direction.
Value 0.0 equals 0° rotation, 0.25 equals 90° and 1.0 equals 360° = 0°.
This can be used to texture the tangent direction.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_anisotropic_rot0.jpg).
Anisotropic rotation on 0.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_anisotropic_rot025.jpg).
Anisotropic rotation on 0.25 (90°).

**Normal**
Normal used for shading; if nothing is connected the default shading normal is used.
**Tangent**
Tangent used for shading; if nothing is connected the default shading tangent is used.

## Properties

Section anchor. ^rst-58b9894b10877842

**Distribution**
Microfacet distribution to use.

- :GGX: GGX microfacet distribution.
**:Multiscatter GGX:**
Takes multiple scattering events between microfacets into account.
This gives more energy conserving results, which would otherwise be visible as excessive darkening.
- :Beckmann: **Cycles Only**
Beckmann microfacet distribution.

## Outputs

Section anchor. ^rst-a76df83f5e9e73f0

**BSDF**
Standard shader output.

## Examples

Section anchor. ^rst-eb3fcd426850514c

**Table — structured rows**
Table option: :widths: auto
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_glossy_example.jpg).
Sharp Glossy example.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_glossy_behavior-sharp.svg).
> Figure option: :width: 308px
Sharp Glossy behavior.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_glossy_rough.jpg).
Rough Glossy example.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_glossy_behavior.svg).
> Figure option: :width: 308px
Rough Glossy behavior.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_anisotropic_example.jpg).
Anisotropic shading with 0° rotation, 90° rotation and textured rotation of the tangent direction.
[Example blend-file ](https://archive.blender.org/wiki/2015/uploads/b/b7/Blender2.65_cycles_anisotropic.blend).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/glossy.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/shader/glossy.html)
