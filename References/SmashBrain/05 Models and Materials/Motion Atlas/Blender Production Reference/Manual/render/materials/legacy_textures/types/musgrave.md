---
title: "Musgrave"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/materials/legacy_textures/types/musgrave.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/types/musgrave.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/types/musgrave.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.MusgraveTexture`. ^rst-2978b057e8411aed

# Musgrave

Section anchor. ^rst-05112e8f8a242c7a

The musgrave texture is used to generate organic materials,
but it is very flexible. You can do nearly everything with it.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_legacy-textures_types_musgrave_panel.png).
Musgrave Texture panels.

## Options

Section anchor. ^rst-c49407a0e5fe10be

**Type**
This procedural texture has five noise types on which the resulting pattern can be based
and they are selectable from a select menu at the top of the tab. The five types are:

  - Hetero Terrain
  - Fractal Brownian Motion (fBm)
  - Hybrid Multifractal
  - Ridged Multifractal
  - Multifractal

These noise types determine the manner in which Blender layers successive copies of the same
pattern on top of each other at varying contrasts and scales.

Examples with Basis: Voronoi: F1, Dimension: 0.5, Lacunarity: 0.15, Octave: 2.0.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_legacy-textures_types_musgrave_heteroterrain.jpg).
> Figure option: :width: 120px
Hetero Terrain.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_legacy-textures_types_musgrave_fbm.jpg).
> Figure option: :width: 120px
Fractal Brownian Motion.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_legacy-textures_types_musgrave_hybridmultifractal.jpg).
> Figure option: :width: 120px
Hybrid Multifractal.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_legacy-textures_types_musgrave_ridgedmultifractal.jpg).
> Figure option: :width: 120px
Ridged Multifractal.

**Column 5:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_legacy-textures_types_musgrave_multifractal.jpg).
> Figure option: :width: 120px
Multifractal.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/types/musgrave.rst#L60).

The main noise types have four characteristics:

**Dimension**
Fractal dimension controls the contrast of a layer relative to the previous layer in the texture.
The higher the fractal dimension, the higher the contrast between each layer,
and thus the more detail shows in the texture.
**Lacunarity**
Lacunarity controls the scaling of each layer of the Musgrave texture,
meaning that each additional layer will have a scale that is the inverse of the value which shows on the button.
i.e. Lacunarity = 2 --> Scale = 1/2 original.
**Octaves**
Octave controls the number of times the original noise pattern is overlaid on itself and
scaled/contrasted with the fractal dimension and lacunarity settings.
**Intensity**
Light intensity. Called *Offset* for *Hetero Terrain*.

The *Hybrid Multifractal* and *Ridged Multifractal* types have these additional settings:

**Offset**
Both have a "Fractal Offset" button that serves as a "sea level"
adjustment and indicates the base height of the resulting bump map.
Bump values below this threshold will be returned as zero.
**Gain**
Setting which determines the range of values created by the function.
The higher the number, the greater the range.
This is a fast way to bring out additional details in a texture where extremes are normally clipped off.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/types/musgrave.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/materials/legacy_textures/types/musgrave.html)
