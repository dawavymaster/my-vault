---
title: "Transform Gizmo"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/input/gizmo/transform_gizmo.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/gizmo/transform_gizmo.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/gizmo/transform_gizmo.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Transform Gizmo
Reference anchor: `bpy.types.GeometryNodeGizmoTransform`. ^rst-7ca1b4babf4797b3

# Transform Gizmo

Section anchor. ^rst-e674d7bb943d8a5b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGizmoTransform.png).
> Figure option: :align: right
> Figure option: :alt: Transform Gizmo Node.
The *Transform Gizmo* node provides a compound gizmo that can control a position, rotation and scale.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGizmoTransform_viewport.png).
> Figure option: :align: right
> Figure option: :alt: The gizmo in the viewport.
## Inputs

Section anchor. ^rst-91a080332db7fa43

**Value**
Special gizmo value socket.
Everything that linked into this socket will be modified when the gizmo is modified.
**Position**
Position of the gizmo in the local space of the object.
**Rotation**
Local orientation of the gizmo.

**Note**
The rotation input is ignored by the 3D viewport if the transform orientation is set to global.

## Properties

Section anchor. ^rst-5507724d085b0e7d

The node has properties in the sidebar which allow disabling parts of the gizmo.
This can be useful when e.g. controlling only a translation or only a rotation.

## Outputs

Section anchor. ^rst-6f890506f1209385

**Transform**
Should be joined into the geometry that is controlled by this gizmo.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/gizmo/transform_gizmo.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/input/gizmo/transform_gizmo.html)
