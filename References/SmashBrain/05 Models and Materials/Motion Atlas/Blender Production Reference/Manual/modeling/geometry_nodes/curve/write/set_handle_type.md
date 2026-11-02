---
title: "Set Handle Type Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/write/set_handle_type.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_handle_type.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_handle_type.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set Handle Type
Reference anchor: `bpy.types.GeometryNodeCurveSetHandles`. ^rst-2c10d2a92963b3cd

# Set Handle Type Node

Section anchor. ^rst-65fd9280fb2ed0a0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCurveSetHandles.webp).
> Figure option: :align: right
> Figure option: :alt: Set Handle Type node.
Sets the handle type for the points on the Bézier curve that are in the selection.

A selection for a certain handle type can be retrieved with
the [Handle Type Selection Node](../read/handle_type_selection.md).

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Curve**
Bézier curve.

**Selection**
The points whose handle types will be changed.

## Properties

Section anchor. ^rst-80ddd3af6ce5dede

**Mode**
Whether to update left or right or both handles.
When both are selected, both the left and the right handles will be updated.

**:Left:**
Update the left handles.
**:Right:**
Update the right handles.

**Handle Type**
The handle type to switch to. See the [Bézier curves](../../../curves/structure.md#^rst-30ae0bc003289a6b)
page for more details on the different handle types.

## Outputs

Section anchor. ^rst-6d41f437e423d226

**Curve**
Standard curve output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/write/set_handle_type.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/write/set_handle_type.html)
