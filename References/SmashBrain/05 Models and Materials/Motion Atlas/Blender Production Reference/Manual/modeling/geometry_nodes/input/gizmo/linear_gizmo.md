---
title: "Linear Gizmo"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/input/gizmo/linear_gizmo.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/gizmo/linear_gizmo.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/gizmo/linear_gizmo.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Linear Gizmo
Reference anchor: `bpy.types.GeometryNodeGizmoLinear`. ^rst-22aef90d44a8f3ed

# Linear Gizmo

Section anchor. ^rst-5e1dcc337a36e146

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGizmoLinear.png).
> Figure option: :align: right
> Figure option: :alt: Linear Gizmo Node.
The *Linear Gizmo* node provides the most widely applicable gizmo. It can e.g. be used to control the height of
something.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGizmoLinear_viewport.png).
> Figure option: :align: right
> Figure option: :alt: The gizmo in the viewport.
## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Value**
Special gizmo value socket.
Everything that linked into this socket will be modified when the gizmo is moved.
**Position**
Position of the gizmo in the local space of the object.
**Direction**
Specifies the direction in with the gizmo points or is moved.

## Properties

Section anchor. ^rst-37ac7d40257a701c

**Color**
Controls which theme color is used for this gizmo.
**Draw Style**
Allows choosing between different styles of the gizmo.

## Outputs

Section anchor. ^rst-e1c65d5e7fad5950

**Transform**
Should be joined into the geometry that is controlled by this gizmo.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/gizmo/linear_gizmo.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/input/gizmo/linear_gizmo.html)
