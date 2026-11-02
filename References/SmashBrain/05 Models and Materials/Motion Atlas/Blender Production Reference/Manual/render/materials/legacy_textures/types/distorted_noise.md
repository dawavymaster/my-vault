---
title: "Distorted Noise"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/materials/legacy_textures/types/distorted_noise.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/types/distorted_noise.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/types/distorted_noise.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.DistortedNoiseTexture`. ^rst-7bec7378284d80f0

# Distorted Noise

Section anchor. ^rst-4af36b843f547bbe

*Distortion Noise* takes the option that you pick from *Noise Basis* and filters it, to create hybrid pattern.
It is often used for grunge but is also very complex and versatile.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_legacy-textures_types_distorted-noise_panel.png).
Distorted Noise Texture panels.

## Options

Section anchor. ^rst-c49407a0e5fe10be

**Noise Basis**
The texture to be distorted.
**Distortion**
The texture to use to distort another.
**Amount**
The amount that *Distortion Noise* affects *Basis*.
**Size**
The size of the noise generated.
**Nabla**
Almost all procedural textures in Blender use derivatives for calculating normals for texture mapping
(except *Blend* and *Magic*). This is important for Normal and Displacement Maps.
The strength of the effect is controlled with the *Nabla* number field.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/types/distorted_noise.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/materials/legacy_textures/types/distorted_noise.html)
