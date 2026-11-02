---
title: "Transparent BSDF"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/shader/transparent.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/transparent.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/transparent.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeBsdfTransparent`. ^rst-e64270d7bf291583

# Transparent BSDF

Section anchor. ^rst-7df451a8380b3f79

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeBsdfTransparent.webp).
> Figure option: :align: right
> Figure option: :alt: Transparent BSDF node.
The *Transparent* BSDF (Bidirectional Scattering Distribution Function)
is used to add transparency without refraction, passing straight through the surface,
as if there were no geometry there. Useful with alpha maps, for example.
This shader [affects light paths somewhat differently](../../cycles/render_settings/light_paths.md#^rst-7cf10c1c9004b544)
than other BSDFs.
Note that only pure white transparent shaders are completely transparent.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Color**
Color of the surface, or physically speaking,
the probability for each wavelength that light is blocked or passes straight through the surface.

## Properties

Section anchor. ^rst-a02d65067e7aa069

This node has no properties.

## Outputs

Section anchor. ^rst-366d8d5ae34debe0

**BSDF**
Standard shader output.

## Examples

Section anchor. ^rst-5187a711e3e793c1

**Table — structured rows**
Table option: :widths: auto
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_transparent_example.jpg).
Transparent shader (pure white).

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_transparent_behavior.svg).
> Figure option: :width: 308px
Transparent shader behavior.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_transparent_example-dark.jpg).
Transparent shader (gray).

**Column 2:**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/transparent.rst#L59).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/transparent.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/shader/transparent.html)
