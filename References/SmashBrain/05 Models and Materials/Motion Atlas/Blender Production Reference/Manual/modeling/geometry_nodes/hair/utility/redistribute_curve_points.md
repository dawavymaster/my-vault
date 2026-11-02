---
title: "Redistribute Curve Points"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/utility/redistribute_curve_points.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/utility/redistribute_curve_points.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/utility/redistribute_curve_points.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Redistribute Curve Points
# Redistribute Curve Points

Section anchor. ^rst-1f129cedf73d289d

The *Redistribute Curve Points* node repositions existing control points so they are
evenly spaced along each curve.
This helps improve uniformity, especially after deformations or procedural
operations that distort point spacing, ensuring consistent interpolation and smoother results.

[External video (not downloaded or viewed)](https://video.blender.org/w/syFssvhthKJUo45B2dxw5W)
## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Curves**
The input geometry containing the curves whose control points will be redistributed.

**Factor**
Controls the strength of the redistribution effect.
A value of 0.0 leaves the curves unchanged, while 1.0 fully applies even spacing.

**Feature Awareness**
Enables a simple feature-preserving algorithm that attempts to maintain
local curve features and direction changes while redistributing points.
This helps keep detailed areas or sharp bends more accurate.

## Outputs

Section anchor. ^rst-e06a9937a4631baf

**Curves**
The resulting geometry with redistributed and evenly spaced curve control points.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/utility/redistribute_curve_points.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/utility/redistribute_curve_points.html)
