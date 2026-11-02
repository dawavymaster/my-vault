---
title: "Fillet Curve Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/operations/fillet_curve.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/fillet_curve.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/fillet_curve.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Fillet Curve
Reference anchor: `bpy.types.GeometryNodeFilletCurve`. ^rst-f63fabcc4f3ff1ab

# Fillet Curve Node

Section anchor. ^rst-919dce762f71b76c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeFilletCurve.webp).
> Figure option: :align: right
> Figure option: :alt: Fillet Curve node.
The *Fillet Curve* rounds corners on curve control points, similar to the effect of
the [Bevel Modifier](../../../modifiers/generate/bevel.md) on a 2D mesh.
However, a key difference is that the rounded portions created by the Fillet Curve node
are always portions of a circle.

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Curve**
Standard geometry input with a curve component.

**Radius**
The radius of the circle portion generated at each fillet.

**Count**
Only in *Poly* mode, the number of control points to add for each fillet.

**Limit Radius**
Whether to limit the maximum value of the radius in order to avoid overlapping fillets.

**Mode**
How to choose number of vertices on fillet

**:Bézier:**
Only two control points will be generated for every filleted control point. The shape generated
by the aligned handles on the generated control points on either side of the fillet is used to
create the circle portion shape, meaning that the number of segments in the fillet shape depends on
the [spline's resolution value](../read/spline_resolution.md).
**:Poly:**
The number of control points generated for each field
input is controlled directly with an integer field input.
This mode works better for poly and NURBS splines.

## Outputs

Section anchor. ^rst-b1d4c860aaae23f9

**Curve**
Standard geometry input with a curve component.

## Examples

Section anchor. ^rst-256c770cfa59f84a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_curve_fillet-curve_example_1.png).
> Figure option: :align: center
The node can be used to round the corners of simple 3D poly splines.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_curve_fillet-curve_example_2.png).
> Figure option: :align: center
The node can be combined with the curve primitive nodes to make more interesting shapes.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/fillet_curve.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/operations/fillet_curve.html)
