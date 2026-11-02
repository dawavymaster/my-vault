---
title: "Blend Hair Curves"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/deformation/blend_hair_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/blend_hair_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/blend_hair_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Blend Hair Curves
# Blend Hair Curves

Section anchor. ^rst-318fc2df9b5f1d44

The *Blend Hair Curves* node smooths or blends the shape of hair curves by averaging
their positions with nearby curves within a specified radius.
This can be used to reduce noise, create more coherent flow in the groom, or
harmonize transitions between clumps of hair.

[External video (not downloaded or viewed)](https://video.blender.org/w/kegHEYG8URADfPpBZ4jRUo)
## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Geometry**
The input geometry containing the hair curves to be blended.

**Factor**
Controls the overall strength of the blending effect.
A value of 0.0 applies no blending, while 1.0 fully averages the selected curves.

**Blend Radius**
Defines the distance used to find neighboring curves that influence the blend.

**Blend Neighbors**
Limits the number of neighboring curves considered during the blending process.
Increasing this value can result in smoother results but slower performance.

**Preserve Length**
When enabled, the length of each curve is maintained during blending.
When disabled, curves may stretch or compress as a result of the averaging.

## Outputs

Section anchor. ^rst-cbd295bca3cd25dc

**Geometry**
The modified geometry with blended hair curves.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/blend_hair_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/deformation/blend_hair_curves.html)
