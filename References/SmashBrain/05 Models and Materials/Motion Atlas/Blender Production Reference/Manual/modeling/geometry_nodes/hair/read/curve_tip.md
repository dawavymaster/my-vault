---
title: "Curve Tip"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/read/curve_tip.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/read/curve_tip.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/read/curve_tip.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Curve Tip
# Curve Tip

Section anchor. ^rst-44b6a8d1ac88ea7a

The *Curve Tip* node outputs information about the tip (end) point of each curve.
It is commonly used in hair grooming, deformation, and simulation setups to control
operations at the ends of curves, such as shaping, alignment, or applying tip-based effects.

[External video (not downloaded or viewed)](https://video.blender.org/w/pcyUMH2SZ2DtwuDVF1bQio)
## Inputs

Section anchor. ^rst-17811d4e6e40dd4f

This node has no inputs.

## Outputs

Section anchor. ^rst-c6e6aca9f2f2f026

**Tip Selection**
A boolean selection that is true only for the tip points of curves.
This can be used to isolate operations that affect only the curve ends.

**Tip Position**
The position of each curve's tip point in 3D space.
Useful for determining the end location of curves, placing instances, or measuring curve length.

**Tip Direction**
A normalized vector representing the direction of the final segment of each curve,
pointing toward the tip.
This can be used for orienting instances or controlling effects based on curve direction.

**Tip Index**
The index of the tip point for each curve.
This corresponds to the last point in the curve's point list.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/read/curve_tip.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/read/curve_tip.html)
