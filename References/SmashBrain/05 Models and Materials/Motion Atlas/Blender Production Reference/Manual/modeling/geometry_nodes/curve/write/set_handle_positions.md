---
title: "Set Handle Positions Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/write/set_handle_positions.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_handle_positions.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_handle_positions.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set Handle Positions
Reference anchor: `bpy.types.GeometryNodeSetCurveHandlePositions`. ^rst-d5c0854f4f25f179

# Set Handle Positions Node

Section anchor. ^rst-f65b6b63c4fa1d5a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSetCurveHandlePositions.webp).
> Figure option: :align: right
> Figure option: :alt: Set Handle Positions node.
The *Set Handle Positions* node sets the positions for the handles of [Bézier curves](../../../curves/structure.md#^rst-6955c452cce8f305).
They can be used to alter the generated shape of the curve.
The input node for this data is the [Curve Handle Positions Node](../read/curve_handle_positions.md).
See the [Bézier curves](../../../curves/structure.md#^rst-30ae0bc003289a6b) page for more details.

**Note**
When the position is changed, *Auto* handle types will be converted to *Aligned*, and *Vector* handle
types will be converted to *Free*.

**Note**
The left and right handles cannot be changed at the same time with this node. That is because it would
break the alignment for left and right handles at the same control point.

## Inputs

Section anchor. ^rst-d333af2103d4d175

**Curve**
Standard geometry input, containing curves.

**Selection**
Whether or not to change the handle position on each control point.
True values mean the resolution will be changed, false values mean
the resolution will remain the same.

**Position**
The new handle position.

**Note**
The handle positions are the global position of the handle, they are not relative to
the position of the corresponding control point.

**Offset**
An optional translation for each handle. This is evaluated at the same time as the *Position* input,
meaning that fields evaluated for it will not reflect the changed position.

## Properties

Section anchor. ^rst-d15a166b988d79bc

**Left / Right**
Whether to set the handle position of the left or right handle.
The *Left* handle is closer to the start of the spline, and the *Right* handle is closer to the end.

## Outputs

Section anchor. ^rst-0a6eec4d4c5a56f0

**Curve**
Standard geometry output.

## Examples

Section anchor. ^rst-c51806218284e352

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_curve_set-handle-positions_example.png).
> Figure option: :align: center
Here, the handles are adjusted to the same position as the control points, but offset down in
the Z direction slightly. With the [Set Spline Type Node](set_spline_type.md),
the curve can be a poly spline in Edit Mode, to make adjustment simpler for the user of the node group.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_handle_positions.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/write/set_handle_positions.html)
