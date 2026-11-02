---
title: "Set Curve Normal Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/write/set_curve_normal.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_curve_normal.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_curve_normal.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set Curve Normal
Reference anchor: `bpy.types.GeometryNodeSetCurveNormal`. ^rst-733ba04c2b80bb0e

# Set Curve Normal Node

Section anchor. ^rst-d0b438f467a23613

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSetCurveNormal.webp).
> Figure option: :align: right
> Figure option: :alt: Set Curve Normal node.
The *Set Curve Normal* controls the method used to calculate curve normals for every curve.

The node doesn't set the normals directly, those are calculated later as necessary.
Combined with the [tilt](../read/curve_tilt.md) attribute value
at each control point, this will define the final normals accessible with the
[Normal Node](../../geometry/read/normal.md).

Internally this node adjusts the values of the `normal_mode` attribute on each curve.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Curve**
Standard geometry input, containing curves.

**Selection**
Whether or not to change the value on each curve.

**Mode**
The method for evaluation of the curve's normals

**:Minimum Twist:**
The final normals are calculated to have the smallest twist around
the curve tangent across the whole curve.
**:Z-Up:**
The final normals are calculated so that they are perpendicular to the Z axis and the tangent.
If a series of points is vertical, the X axis is used.
**:Free:**
Use the stored custom normal attribute (`custom_normal`) as the final normals.

This mode adds a *Normal* input that can be used to set the value of the custom normal.

**Note**
Custom normals are not rotation invariant,
meaning normals must be set **after** any rotation transformations;
i.e. at the end of the node tree or at the bottom of the modifier stack.

**Normal **Free****
Input for the custom normal attribute (`custom_normal`) when using *Free* mode.

## Outputs

Section anchor. ^rst-b3ebc2cd1c4bb34a

**Curve**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_curve_normal.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/write/set_curve_normal.html)
