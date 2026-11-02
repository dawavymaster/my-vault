---
title: "Quadratic Bézier Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/primitives/quadratic_bezier.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/primitives/quadratic_bezier.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/primitives/quadratic_bezier.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Quadratic Bézier
Reference anchor: `bpy.types.GeometryNodeCurveQuadraticBezier`. ^rst-d8d890bdf6cdb45b

# Quadratic Bézier Node

Section anchor. ^rst-1deefa29718626a7

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCurveQuadraticBezier.webp).
> Figure option: :align: right
> Figure option: :alt: Quadratic Bézier Node.
The *Quadratic Bézier* node generates a poly spline curve from the given control points.
The generated shape is a parabola.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Resolution**
The number of edges on the curve.

**Start, Middle, End**
Positions of the three control points.
The generated curve passes through the two end points, and is tangent to the lines between
the middle point and the two end points.

## Outputs

Section anchor. ^rst-0bd61353978ea2af

**Curve**
Poly spline generated from the inputs.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/primitives/quadratic_bezier.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/primitives/quadratic_bezier.html)
