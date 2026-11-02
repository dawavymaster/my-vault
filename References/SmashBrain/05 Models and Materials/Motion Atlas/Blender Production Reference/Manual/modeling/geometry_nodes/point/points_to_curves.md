---
title: "Points to Curves Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/point/points_to_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/points_to_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/points_to_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Points to Curves
Reference anchor: `bpy.types.GeometryNodePointsToCurves`. ^rst-6a5f9c0c97519166

# Points to Curves Node

Section anchor. ^rst-77e830d3e6bacdb8

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodePointsToCurves.webp).
> Figure option: :align: right
> Figure option: :alt: Points to Curves node.
> Figure option: :width: 250px
The *Points to Curves* node generates a [Curves](../../curves/introduction.md) geometry by taking all
points and inserting them to new curves. All [Attributes](../attributes_reference.md)
from points are propagated to [Curve Points](../attributes_reference.md#^rst-61216617675fb2cb).
[Built-in](../attributes_reference.md#^rst-3a6ae89b37bafd76) curves attributes stored in points will be ignored.

**Tip**
To simplify thinking about points, attributes and their positions in each curve,
The weight of each point in curve can be associated with a point attributes value.
The sorting and grouping will be reflected on the attributes as like on the Weight and Group ID.

## Inputs

Section anchor. ^rst-e74ada6439f09ea8

**Points**
The Point Cloud geometry component.

**Curve Group ID**
All points with the same Group ID value will be joined in the same curve.
The value of Group ID can be any value (negative, zero, or infinity, etc.).
All created curves must have at least a single point.
The order of curves depends both on Group ID value and on the order of Group ID values in the Point Cloud.

**Weight**
If the curve contains more than one Point, the Weight of each Point is used to define the
order of all points in curve via sorting. The goal of sorting is to have points with the minimal
Weight value at the start of curve and the maximum Weight at the end of curve.

**Note**
If points of curve have the same Weight value, the order will be the same as its original relative location.
Without any Weight and Group ID inputs, each point will have the same indices in the curve.

## Outputs

Section anchor. ^rst-dd8fb767d710e375

**Curves**
The curves with all copied points from the Point Cloud,
but joined in curves. All other components aren't saved.
The resulting curves are always non-cyclic.

## Examples

Section anchor. ^rst-a539036e586b7038

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_points-to-curves.png).
The above example creates a curve Array with connections between curves.
This is created by duplicating the [Arc primitive](../curve/primitives/arc.md)
curve with the [Duplicate Elements Node](../geometry/operations/duplicate_elements.md).
Each curve is shifted in a top direction based on its index value.
All the curves are converted to the Point Cloud by the
[Curve to Points Node](../curve/operations/curve_to_points.md).
Finally, the points are converted to curves by the Points to Curves node.

All the Points of the resulting Curves geometry have the same
attributes as points on the initial Arc primitive.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/points_to_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/point/points_to_curves.html)
