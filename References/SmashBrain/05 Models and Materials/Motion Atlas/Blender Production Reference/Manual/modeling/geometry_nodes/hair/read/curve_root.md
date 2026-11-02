---
title: "Curve Root"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/read/curve_root.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/read/curve_root.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/read/curve_root.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Curve Root
# Curve Root

Section anchor. ^rst-6dcb2231d285dc74

The *Curve Root* node outputs information related to the root point of each curve.
It is commonly used in hair grooming and procedural setups to anchor deformations,
apply transformations relative to the curve base, or isolate operations affecting
only the roots.

[External video (not downloaded or viewed)](https://video.blender.org/w/mMFF7YU4uJ7SXtJR7BdV5Q)
## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

This node has no inputs.

## Outputs

Section anchor. ^rst-8b4bc1719661caac

**Root Selection**
A boolean selection that is `true` only for the root points of curves.
This is useful for applying operations exclusively at the curve base.

**Root Position**
The position of each curve's root point in 3D space.
This can be used for aligning objects, sampling data from a surface, or generating root-based effects.

**Root Direction**
A normalized vector representing the direction of the first segment of the curve,
pointing away from the root toward the next control point.
This is useful for orienting instances or determining the initial growth direction of the curve.

**Root Index**
The index of the root point for each curve.
This is typically 0 for every curve, but it can be used to identify root points
when processing multiple curves together.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/read/curve_root.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/read/curve_root.html)
