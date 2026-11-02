---
title: "Face Group Boundaries Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/read/face_group_boundaries.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/face_group_boundaries.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/face_group_boundaries.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Face Group Boundaries
Reference anchor: `bpy.types.GeometryNodeMeshFaceSetBoundaries`. ^rst-f80a6eb371861ac7

# Face Group Boundaries Node

Section anchor. ^rst-050f90587a6251fe

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeMeshFaceSetBoundaries.webp).
> Figure option: :align: right
> Figure option: :alt: Face Group Boundaries node.
The *Face Group Boundaries Node* finds the edges which lie on the boundaries of
specified regions. These edges could be used to mark seams for UV unwrapping,
for example.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Face Group ID**
Identifier for which group of faces this face belongs to. All contiguous faces
with the same value are in the same region.

## Output

Section anchor. ^rst-1b05b3c78eb456d5

**Boundary Edges**
Selection of the boundary edges of the different face sets. An edge is
considered to be at the boundary if it lies on at least two faces with
different identifiers.

## Examples

Section anchor. ^rst-95a0e476882465f6

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_face-set-boundaries_voronoi-seams.png).
Combined with the [UV Unwrap Node](../uv/uv_unwrap.md),
this node is used to turn the face sets (right cube) into a UV map for a texture (left cube).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/face_group_boundaries.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/read/face_group_boundaries.html)
