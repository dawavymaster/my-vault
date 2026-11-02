---
title: "Sheen BSDF"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/shader/sheen.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/sheen.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/sheen.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeBsdfSheen`. ^rst-59231f3417d34b27

# Sheen BSDF

Section anchor. ^rst-8bb8652cc6f53a61

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeBsdfSheen.png).
> Figure option: :align: right
> Figure option: :alt: Sheen BSDF node.
**Cycles Only**

The *Sheen* BSDF (Bidirectional Scattering Distribution Function)
is used to add reflection to materials that have micro surface details such as cloth or dust.
This shader is intended to be layered on top of other shaders such as
[dielectric](../../../glossary/index.md#^rst-177408208c127440) or metallic shader setups.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Color**
Color of the surface, or physically speaking, the probability that light is reflected for each wavelength.
**Roughness**
Controls the amount of color that is reflected back to the camera,
higher values reflect more color and can give a dusty appearance, while lower values look fuzzy and darker.
**Normal**
Normal used for shading; if nothing is connected the default shading normal is used.

## Properties

Section anchor. ^rst-37ac7d40257a701c

**Distribution**
Sheen shading model.

- :Ashikhmin: Classic Ashikhmin velvet, used in Blender versions prior to 4.0
- :Microfiber: Microflake-based model of multiple scattering between normal-oriented fibers.

## Outputs

Section anchor. ^rst-6f890506f1209385

**BSDF**
Standard shader output.

## Examples

Section anchor. ^rst-9ca2b53c094d09d4

**Table — structured rows**
Table option: :widths: auto
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_sheen_example.png).
The Sheen shader example.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_sheen_behavior.svg).
> Figure option: :width: 308px
The Sheen shader behavior.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/sheen.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/shader/sheen.html)
