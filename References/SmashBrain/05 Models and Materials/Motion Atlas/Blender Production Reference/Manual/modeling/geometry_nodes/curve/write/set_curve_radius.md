---
title: "Set Curve Radius Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/write/set_curve_radius.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_curve_radius.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_curve_radius.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set Curve Radius
Reference anchor: `bpy.types.GeometryNodeSetCurveRadius`. ^rst-24e3eaef056a47b0

# Set Curve Radius Node

Section anchor. ^rst-0c0bf196ec7a30de

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSetCurveRadius.webp).
> Figure option: :align: right
> Figure option: :alt: Set Curve Radius node.
The *Set Curve Radius* node controls the radius of the curve, used for operations like the size of the profile
in the [Curve to Mesh](../operations/curve_to_mesh.md) node. The value is set for
every control point, and is then interpolated to each evaluated point in between the control points.

The input node for this data is the [Radius node](../../geometry/read/radius.md).

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Curve**
Standard geometry input, containing curves.

**Selection**
Whether or not to change the value on each control point. True values mean the value will be changed,
false values mean the value will remain the same.

**Radius**
The radius value for each control point.

## Outputs

Section anchor. ^rst-366d8d5ae34debe0

**Geometry**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_curve_radius.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/write/set_curve_radius.html)
