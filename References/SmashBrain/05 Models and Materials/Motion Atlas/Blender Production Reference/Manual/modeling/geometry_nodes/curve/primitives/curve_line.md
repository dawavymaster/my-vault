---
title: "Curve Line Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/primitives/curve_line.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/primitives/curve_line.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/primitives/curve_line.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Curve Line
Reference anchor: `bpy.types.GeometryNodeCurvePrimitiveLine`. ^rst-dd98be163b49c14b

# Curve Line Node

Section anchor. ^rst-052de626ee240310

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCurvePrimitiveLine.webp).
> Figure option: :alt: Curve Line node.
The *Curve Line* node generates poly spline line.

## Inputs

Section anchor. ^rst-17811d4e6e40dd4f

**Start**
Position of the first control point.

**End**
Position of the second control point.
This is only available in the *Points* mode.

**Direction**
Direction the line is going in.
The length of this vector does not matter.
This is only available in the *Direction* mode.

**Length**
Length of the line.
This is only available in the *Direction* mode.

## Properties

Section anchor. ^rst-5507724d085b0e7d

**Mode:**
**:Points:**
Define the spline with start and end points.
**:Direction:**
Define the spline with a start, direction and length.

## Outputs

Section anchor. ^rst-1883225af93a1162

**Curve**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/primitives/curve_line.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/primitives/curve_line.html)
