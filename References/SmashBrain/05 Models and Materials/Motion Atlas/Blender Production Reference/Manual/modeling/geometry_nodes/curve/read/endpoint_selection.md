---
title: "Endpoint Selection Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/read/endpoint_selection.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/read/endpoint_selection.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/read/endpoint_selection.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Endpoint Selection
Reference anchor: `bpy.types.GeometryNodeCurveEndpointSelection`. ^rst-d2080afa8a864815

# Endpoint Selection Node

Section anchor. ^rst-456e157f7ddcbe6b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCurveEndpointSelection.webp).
> Figure option: :align: right
> Figure option: :alt: Endpoint Selection node.
The *Endpoint Selection* node provides a selection for an arbitrary number of endpoints in each spline in a curve.

**Note**
The selection operates for every control point. This may not correspond to the evaluated
points displayed in the viewport for NURBS and Bézier splines, where one control point may
correspond to many evaluated points.

**Tip**
To use this data after the curve has been converted to another data type like mesh or a point cloud,
the [Capture Attribute Node](../../attribute/capture_attribute.md) can be used.

## Inputs

Section anchor. ^rst-3c913407e636edd1

**Start Size**
The number of points to select from the start.

**End Size**
The number of points to select from the end.

## Outputs

Section anchor. ^rst-20bbde20235969a4

**Selection**
Selection of the start and end of each spline of the curve.

## Examples

Section anchor. ^rst-cf8cdbfdffe6a31c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_curve_endpoint-selection_example.png).
> Figure option: :align: center
Anywhere the geometry is a curve, this node can be used to generate a selection of
only the first and last points of each spline. Here, the *Points* input of
the [Instance on Points Node](../../instances/instance_on_points.md) is a curve
consisting of the poly spline shown in Edit Mode.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/read/endpoint_selection.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/read/endpoint_selection.html)
