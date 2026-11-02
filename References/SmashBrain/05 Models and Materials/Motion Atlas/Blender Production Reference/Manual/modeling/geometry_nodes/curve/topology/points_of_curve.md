---
title: "Points of Curve Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/topology/points_of_curve.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/topology/points_of_curve.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/topology/points_of_curve.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Points of Curve
Reference anchor: `bpy.types.GeometryNodePointsOfCurve`. ^rst-a8447104a7b39757

# Points of Curve Node

Section anchor. ^rst-ec8d9c2efb31c294

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodePointsOfCurve.webp).
> Figure option: :align: right
> Figure option: :alt: Points of Curve node.
The *Points of Curve* node retrieves indices of specific control points in a curve.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Curve Index**
The index of the input curve.

**Note**
By default this uses the [index](../../geometry/read/input_index.md)
from the field context, which makes it important that the node is evaluated on
the curve domain.

**Weights**
Values used to sort the curve's control points.
By default the control points are sorted by index, so the control points with the smallest indices come first.

**Sort Index**
Which of the sorted control points to use for the *Point Index* output. If the value is larger than
the total number of control points, it will wrap around to the beginning.

## Outputs

Section anchor. ^rst-20bbde20235969a4

**Point Index**
The index of one of the curve's control points, chosen by the *Sort Index* input.

**Total**
The number of control points in the curve.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/topology/points_of_curve.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/topology/points_of_curve.html)
