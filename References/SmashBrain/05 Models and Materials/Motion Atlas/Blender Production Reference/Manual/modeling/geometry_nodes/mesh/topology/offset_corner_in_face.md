---
title: "Offset Corner in Face Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/topology/offset_corner_in_face.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/topology/offset_corner_in_face.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/topology/offset_corner_in_face.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Offset Corner in Face
Reference anchor: `bpy.types.GeometryNodeOffsetCornerInFace`. ^rst-60454d1ed4d7bc3d

# Offset Corner in Face Node

Section anchor. ^rst-e1bd9fe83a5e4de7

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeOffsetCornerInFace.webp).
> Figure option: :align: right
> Figure option: :alt: Offset Corner in Face node.
Retrieves another corner in the same face as the input corner.
This is like "rotating" the input corner around in its face.

Conceptually the operation is similar to the
[Offset Point in Curve Node](../../curve/topology/offset_point_in_curve.md).

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Corner Index**
The index of the input face corner.

**Note**
If this input is not connected, it uses the
[index](../../geometry/read/input_index.md)
of the context item, which means it's important that the node is evaluated
in the Face Corner domain.

**Offset**
The number of corners to move around the face before finding the result,
circling back to the first corner if necessary.

## Outputs

Section anchor. ^rst-cbd295bca3cd25dc

**Corner Index**
The index of the offset face corner.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/topology/offset_corner_in_face.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/topology/offset_corner_in_face.html)
