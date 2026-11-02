---
title: "Mesh to SDF Grid Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/operations/mesh_to_sdf_grid.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/mesh_to_sdf_grid.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/mesh_to_sdf_grid.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Mesh to SDF Grid
Reference anchor: `bpy.types.GeometryNodeMeshToSDFGrid`. ^rst-789769b111574bd3

# Mesh to SDF Grid Node

Section anchor. ^rst-90b042e60ea94e93

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeMeshToSDFGrid.webp).
> Figure option: :align: right
> Figure option: :alt: Mesh to SDF Grid node.
The *Mesh to SDF Grid* node converts a mesh into a Signed Distance Field (SDF)
grid. Each voxel in the resulting grid stores the shortest distance to the
surface of the mesh, with the sign indicating whether the voxel is inside or
outside the mesh.

Positive values represent distances outside the mesh, negative values represent
distances inside the mesh, and zero corresponds to the mesh surface.
SDF grids are useful for many applications, including surface reconstruction,
collision detection, morphing, and volumetric modeling.

## Inputs

Section anchor. ^rst-d289e2f817e758e0

**Mesh**
The input mesh whose volume is converted into a signed distance field grid.

**Voxel Size**
The size of each voxel in object space units.
Smaller values produce higher-resolution fields that more accurately capture
surface details, but require more memory and computation.

**Band Width**
The width of the active voxel band around the mesh surface, measured in voxels.
Only voxels within this band store meaningful signed distance values.
Increasing this value captures a wider region around the surface at the cost
of additional memory.

## Outputs

Section anchor. ^rst-6f890506f1209385

**SDF Grid**
A float grid representing the signed distance field of the mesh.
Each voxel contains the shortest signed distance to the nearest surface
point of the mesh, with negative values inside and positive values outside.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/mesh_to_sdf_grid.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/operations/mesh_to_sdf_grid.html)
