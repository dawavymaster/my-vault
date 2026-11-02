---
title: "Curve of Point Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/topology/curve_of_point.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/topology/curve_of_point.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/topology/curve_of_point.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Curve of Point
Reference anchor: `bpy.types.GeometryNodeCurveOfPoint`. ^rst-ff2fa93842e1f1ec

# Curve of Point Node

Section anchor. ^rst-b7c3834740d20a2a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCurveOfPoint.webp).
> Figure option: :align: right
> Figure option: :alt: Curve of Point node.
The *Curve of Point* node retrieves the index of the curve a control point is part of.
This node is conceptually similar to the [Face of Corner Node](../../mesh/topology/face_of_corner.md).

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Point Index**
The index of the input control point.

**Note**
By default this uses the [index](../../geometry/read/input_index.md)
from the field context, which makes it important that the node is evaluated on
the point domain.

## Outputs

Section anchor. ^rst-ed94acd5cb431203

**Curve Index**
The index of the curve the control point is part of.

**Index in Curve**
How far along the control point is along its curve, with a value of 0 for the first point in each curve.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/topology/curve_of_point.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/topology/curve_of_point.html)
