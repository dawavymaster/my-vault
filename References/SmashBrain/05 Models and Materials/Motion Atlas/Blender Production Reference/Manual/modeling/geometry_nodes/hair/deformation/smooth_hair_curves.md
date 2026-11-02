---
title: "Smooth Hair Curves"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/deformation/smooth_hair_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/smooth_hair_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/smooth_hair_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Smooth Hair Curves
# Smooth Hair Curves

Section anchor. ^rst-22ad8a28ec516116

The *Smooth Hair Curves* node relaxes and evens out the shape of hair curves by averaging
their control points over multiple iterations.
It is useful for reducing noise, smoothing deformation artifacts, or refining groomed hair shapes
after other operations such as frizz or noise deformation.

[External video (not downloaded or viewed)](https://video.blender.org/w/7fpUB2eRT6zjMyHRzJ2ZoJ)
## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Geometry**
The input geometry containing the hair curves to smooth.

**Amount**
Controls the strength of the smoothing operation.
Positive values smooth the curves by averaging point positions.
Negative values exaggerate the differences between points, creating a crumpled or distorted effect.

**Shape**
Defines how the smoothing influence changes along the curve length.
A value of 0.0 applies a constant effect, while 0.5 results in a linear falloff from root to tip.

**Iterations**
The number of smoothing steps applied.
Increasing this value produces smoother results but may increase processing time.

**Weight**
A per-point weighting factor that controls how much each point contributes to the smoothing.
Values closer to 0 reduce smoothing influence at those points.

**Lock Tips**
When enabled, the tips of the curves remain fixed, preventing them from moving during smoothing.

**Preserve Length**
When enabled, maintains the original length of each curve during deformation.
When disabled, smoothing may slightly shorten the curves.

## Outputs

Section anchor. ^rst-bf8c7535ad208cb9

**Geometry**
The resulting geometry with smoothed hair curves.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/smooth_hair_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/deformation/smooth_hair_curves.html)
