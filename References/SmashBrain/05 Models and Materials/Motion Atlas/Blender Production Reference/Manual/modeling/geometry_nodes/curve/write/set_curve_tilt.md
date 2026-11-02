---
title: "Set Curve Tilt Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/write/set_curve_tilt.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_curve_tilt.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_curve_tilt.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set Curve Tilt
Reference anchor: `bpy.types.GeometryNodeSetCurveTilt`. ^rst-29f6a54c2a70cf77

# Set Curve Tilt Node

Section anchor. ^rst-362f8f541c6c86ad

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSetCurveTilt.webp).
> Figure option: :align: right
> Figure option: :alt: Set Curve Tilt node.
The *Set Curve Tilt* controls the tilt angle at each curve control point.
That angle rotates normal vector which is generated at each point
when evaluating the curve. The normal then can be retrieved with
the [Normal Node](../../geometry/read/normal.md).

The rotation of the normal vector is an [Axis Angle](../../../../glossary/index.md#^rst-0b68477d17ca1306) rotation.
It is the same as the [Vector Rotate](../../utilities/vector/vector_rotate.md) operation
with the tangent vector as the axis, the raw evaluated normal is used as
the original vector, and the tilt as the rotation angle.

The input node for this data is the [Curve Tilt Node](../read/curve_tilt.md).

## Inputs

Section anchor. ^rst-e74ada6439f09ea8

**Curve**
Standard geometry input, containing curves.

**Selection**
Whether or not to change the value on each control point. True values mean the value will be changed,
false values mean the value will remain the same.

**Tilt**
The tilt angle for each control point.

## Outputs

Section anchor. ^rst-0a9edfd3162e9a80

**Curve**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_curve_tilt.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/write/set_curve_tilt.html)
