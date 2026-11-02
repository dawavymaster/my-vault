---
title: "Trim Curve Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/operations/trim_curve.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/trim_curve.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/trim_curve.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Trim Curve
Reference anchor: `bpy.types.GeometryNodeTrimCurve`. ^rst-d402597bbcce0c6b

# Trim Curve Node

Section anchor. ^rst-49721ab4c8ccde27

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeTrimCurve.webp).
> Figure option: :align: center
> Figure option: :alt: Trim Curve node.
The *Trim Curve* node shortens each spline in the curve by removing sections at
the start and end of each spline.

Bézier splines will still be Bézier splines in the output, with the first and last control point and
its handles moved as necessary to preserve the shape.
NURBS splines will be transformed into poly splines in order to be trimmed.

**Warning**
Currently the Trim Curve node does not support
[cyclic](../read/is_spline_cyclic.md) splines.

**Note**
Since curve [normals](../../geometry/read/normal.md) are calculated the final curve,
this node may change the resulting normals when the **Minimum** twist method is used, since the **Minimum**
method considers the entire length of the curve to decide the final normals. In some cases the
[Capture Attribute Node](../../attribute/capture_attribute.md) could be used to avoid this,
by saving the original normals to be used later.

## Inputs

Section anchor. ^rst-ebb1e8a2fd9c394e

**Curve**
Standard geometry input with a curve component.

**Selection**
A boolean field input for each curve indicating whether it is trimmed or not.

**Start**
The factor or length used to determine where to start each output spline.

**Note**
If the *Start* input is larger than the *End*, then the resulting spline
will have a single point, located at the sample location of the *Start* value.

**End**
The factor or length used to determine where to end each output spline.

## Properties

Section anchor. ^rst-70fc9c92918c4f30

**Mode**
How to find endpoint positions for the trimmed spline.

**:Factor:**
Find the endpoint positions using a factor of each spline's length.
The input values should be between 0 or 1.
**:Length:**
Find the endpoint positions using a length from the start of each spline.
The input values should be between 0 and the length of the splines.

## Outputs

Section anchor. ^rst-557910e2a907e745

**Curve**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/trim_curve.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/operations/trim_curve.html)
