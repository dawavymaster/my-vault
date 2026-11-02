---
title: "Straighten Hair Curves"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/deformation/straighten_hair_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/straighten_hair_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/straighten_hair_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Straighten Hair Curves
# Straighten Hair Curves

Section anchor. ^rst-f777483a847489c5

The *Straighten Hair Curves* node aligns the points of each hair curve along a straight line
between its root and tip.
This can be used to relax curly or noisy hair, create stylized grooms, or prepare curves
for further deformation or simulation.

[External video (not downloaded or viewed)](https://video.blender.org/w/grmo32udHpGWz2TwdEp9GD)
## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Geometry**
The input geometry containing the hair curves to straighten.

**Amount**
Controls how much each curve is straightened.
A value of 0.0 leaves the hair unchanged, while 1.0 fully aligns points along a straight line.
Negative values exaggerate curve irregularities, causing crumpling or distortion.

**Shape**
Defines how the straightening influence changes along the length of each curve.
A value of 0.0 applies a constant effect, while 0.5 produces a linear falloff from root to tip.

**Preserve Length**
When enabled, keeps the original length of each curve during deformation.
When disabled, curves may shorten or stretch slightly as they are straightened.

## Outputs

Section anchor. ^rst-dd786ff9a6986d41

**Geometry**
The resulting geometry with straightened hair curves.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/straighten_hair_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/deformation/straighten_hair_curves.html)
