---
title: "Mesh Island Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/read/mesh_island.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/mesh_island.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/mesh_island.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Mesh Island
Reference anchor: `bpy.types.GeometryNodeInputMeshIsland`. ^rst-28632bb609fc6198

# Mesh Island Node

Section anchor. ^rst-408015bd80999c11

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeInputMeshIsland.webp).
> Figure option: :align: right
> Figure option: :alt: Mesh Island Node.
The *Mesh Island* node outputs information about separate connected regions, or "islands" of a mesh.
Whenever two vertices are connected together by an edge, they are considered as part of the same island,
and will have the same *Island Index* output.

This node's behavior is similar to the [Select Linked](../../../meshes/selecting/linked.md#^rst-38c1e0ee8d9955ca) operator
in edit mode, or the *Random per Island* output of the
[Geometry shader node](../../../../render/shader_nodes/input/geometry.md).

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

This node has no inputs.

## Outputs

Section anchor. ^rst-e697f29e7a1775d0

**Island Index**
The index of each vertex's island. Indices are decided based on the
lowest vertex index contained in each island.

**Island Count**
The total number of mesh islands. This is a single value, and does not vary per element.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/mesh_island.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/read/mesh_island.html)
