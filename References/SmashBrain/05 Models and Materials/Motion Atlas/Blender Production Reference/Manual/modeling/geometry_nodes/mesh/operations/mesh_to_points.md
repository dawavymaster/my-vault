---
title: "Mesh to Points Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/operations/mesh_to_points.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/mesh_to_points.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/mesh_to_points.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Mesh to Points
Reference anchor: `bpy.types.GeometryNodeMeshToPoints`. ^rst-0e5f2c54a1d34cf6

# Mesh to Points Node

Section anchor. ^rst-eb97a25736f49b3a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeMeshToPoints.webp).
> Figure option: :align: right
> Figure option: :alt: Mesh to Points node.
The *Mesh to Points* node generates a point cloud from a mesh.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Mesh**
Standard Mesh input.

**Selection**
The meshes used to generate a point cloud.

**Position**
Positions of generated points. By default, this input is the same as
if the [Position Node](../../geometry/read/position.md) was connected.

**Radius**
Radii of generated points.

## Properties

Section anchor. ^rst-53407c235084421a

**Mode**
**:Vertices:**
Points are generated for each vertex.
**:Edges:**
Points are generated for each edge, at the middle of each edge, by default.
**:Faces:**
Points are generated for each face, at the average of all of each face's vertices, by default.
**:Corners:**
Points are generated for each corner. The points are all placed at the location of each
corners vertex, so they will overlap by default.

## Outputs

Section anchor. ^rst-b1d4c860aaae23f9

**Points**
Generated point cloud.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/mesh_to_points.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/operations/mesh_to_points.html)
