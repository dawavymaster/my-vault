---
title: "Curve Handle Positions Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/read/curve_handle_positions.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/read/curve_handle_positions.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/read/curve_handle_positions.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Curve Handle Position
Reference anchor: `bpy.types.GeometryNodeInputCurveHandlePositions`. ^rst-9bd3a44f4584a349

# Curve Handle Positions Node

Section anchor. ^rst-600a1b5b1224eddb

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeInputCurveHandlePositions.webp).
> Figure option: :align: right
> Figure option: :alt: Curve Handle Position node.
Gets the two handle positions of each control point in a Bézier spline.

You can use the [Set Handle Positions Node](../write/set_handle_positions.md)
to change these positions.

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Relative**
Output the handle positions relative to the control point
instead of in the local space of the geometry.

## Outputs

Section anchor. ^rst-9e0305aa5a12436f

**Left**
The position of the control point's left handle.

**Right**
The position of the control point's right handle.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/read/curve_handle_positions.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/read/curve_handle_positions.html)
