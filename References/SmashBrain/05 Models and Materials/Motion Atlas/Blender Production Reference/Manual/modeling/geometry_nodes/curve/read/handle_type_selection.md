---
title: "Handle Type Selection Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/read/handle_type_selection.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/read/handle_type_selection.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/read/handle_type_selection.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Handle Type Selection
Reference anchor: `bpy.types.GeometryNodeCurveHandleTypeSelection`. ^rst-738bc175f9631a35

# Handle Type Selection Node

Section anchor. ^rst-f4700140181cf229

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCurveHandleTypeSelection.webp).
> Figure option: :align: center
> Figure option: :alt: The Handle Type Selection node.
Creates a selection based on the handle types of the control points.

The handle type of each control point can be changed with the
[Set Handle Type Node](../write/set_handle_type.md).

## Inputs

Section anchor. ^rst-b5966dcc54711a53

This node has no inputs.

## Properties

Section anchor. ^rst-1dd00a087c43e303

**Mode**
Whether to consider left and/or right handles.
When both are selected, the output value is true
if either of the handles are of the chosen type.

**:Left:**
Consider the left handle.
**:Right:**
Consider the right handle.

**Handle Type**
Handle type for which the selection will be true.
See the [Bézier curves](../../../curves/structure.md#^rst-30ae0bc003289a6b) page for more details
on the different handle types.

## Outputs

Section anchor. ^rst-2bbeec486521dcca

**Selection**
Boolean field set to true wherever the handle type matches.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/read/handle_type_selection.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/read/handle_type_selection.html)
