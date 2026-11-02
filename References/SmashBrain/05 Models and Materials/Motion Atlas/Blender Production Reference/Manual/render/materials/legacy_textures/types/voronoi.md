---
title: "Voronoi"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/materials/legacy_textures/types/voronoi.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/types/voronoi.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/types/voronoi.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.VoronoiTexture`. ^rst-b14cee56c000e009

# Voronoi

Section anchor. ^rst-38bd0e5b6576acc2

The Voronoi texture is used to generate very convincing Metal,
especially the "Hammered" effect. Organic shaders (e.g. scales, veins in skin).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_legacy-textures_types_voronoi_panel.png).
Voronoi Texture panels.

## Options

Section anchor. ^rst-c49407a0e5fe10be

**Distance Metric**
This procedural texture has seven Distance Metric options.
These determine the algorithm to find the distance between cells of the texture. These options are:

  - Minkowski
  - Minkowski 4
  - Minkowski 1/2
  - Chebychev
  - Manhattan
  - Distance Squared
  - Actual Distance

The *Minkowski* setting has a user definable value (the *Exponent* button)
which determines the Minkowski exponent *e* of the distance function:

(*x*\ <sup>e</sup> + *y*\ <sup>e</sup> + *z*\ <sup>e</sup>)\ <sup>1/e</sup>

A value of one produces the *Manhattan* distance metric, a value less than one produces stars
(at 0.5, it gives a *Minkowski 1/2*), and higher values produce square cells
(at 4.0, it gives a *Minkowski 4*, at 10.0, a *Chebychev*).
So nearly all Distance Settings are basically the same -- a variation of *Minkowski*.

You can get irregularly-shaped rounded cells with
the *Actual Distance* / *Distance Squared* options.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_legacy-textures_types_voronoi_minkowski0-5.jpg).
> Figure option: :width: 200px
Minkowski Exponent: 0.5 (Minkowski 1/2).

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_legacy-textures_types_voronoi_minkowski1.jpg).
> Figure option: :width: 200px
Minkowski Exponent: 1 (Manhattan).

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_legacy-textures_types_voronoi_minkowski2.jpg).
> Figure option: :width: 200px
Minkowski Exponent: 2 (Actual Distance).

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_legacy-textures_types_voronoi_minkowski4.jpg).
> Figure option: :width: 200px
Minkowski Exponent: 4 (Minkowski 4).

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_legacy-textures_types_voronoi_minkowski10.jpg).
> Figure option: :width: 200px
Minkowski Exponent: 10 (Chebychev).

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_legacy-textures_types_voronoi_distancesquared.jpg).
> Figure option: :width: 200px
Distance Squared (more contrast than Actual Distance).

**Feature Weights**
These four sliders at the bottom of the Voronoi panel represent the values of the four Worley constants,
which are used to calculate the distances between each cell in the texture based on the distance metric.
Adjusting these values can have some interesting effects on the end result...

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/types/voronoi.rst#L80).

**Coloring**
Four settings (*Intensity*, *Position*, *Position and Outline*, and *Position, Outline, and Intensity*)
that can use four different noise basis as methods to calculate color and intensity of the texture output.
This gives the Voronoi texture you create with the "Worley Sliders"
a completely different appearance and is the equivalent of the noise basis setting found on the other textures.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/legacy_textures/types/voronoi.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/materials/legacy_textures/types/voronoi.html)
