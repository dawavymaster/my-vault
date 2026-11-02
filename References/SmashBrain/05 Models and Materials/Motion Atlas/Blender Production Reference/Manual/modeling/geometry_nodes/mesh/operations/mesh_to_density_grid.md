---
title: "Mesh to Density Grid Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/operations/mesh_to_density_grid.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/mesh_to_density_grid.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/mesh_to_density_grid.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Mesh to Density Grid
Reference anchor: `bpy.types.GeometryNodeMeshToDensityGrid`. ^rst-140419ea050cb87f

# Mesh to Density Grid Node

Section anchor. ^rst-233ba685dbb8f013

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeMeshToDensityGrid.webp).
> Figure option: :align: right
> Figure option: :alt: Mesh to Density Grid node.
The *Mesh to Density Grid* node converts a mesh into a **density grid**, where
each voxel stores a scalar value representing how far it lies inside or near
the surface of the mesh. This can be used to generate fog volumes, soft-body
representations, or as input to volumetric and field-based effects.

The resulting grid contains smooth gradients that transition from high values
inside the mesh to low values outside, allowing for continuous blending and
sampling operations.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Mesh**
The input mesh to be converted into a density grid.
The mesh defines the surface that will be voxelized.

**Density**
The scalar value assigned to voxels inside the mesh.
Typically a value of `1.0` for full density and `0.0` for empty space,
though any scalar range can be used to represent material thickness or opacity.

**Voxel Size**
The size of each voxel in object space units.
Smaller values produce higher-resolution grids with more detail, while
larger values reduce detail but improve performance and memory efficiency.

**Gradient Width**
The width of the gradient region inside the mesh.
Controls how smoothly the density falls off from the interior toward the
exterior. Larger values create a broader transition, while smaller values
produce a sharper surface boundary.

## Outputs

Section anchor. ^rst-bf8c7535ad208cb9

**Density Grid**
The resulting float grid representing the density of the mesh.
Voxels inside the mesh will have higher density values, while voxels
outside the mesh will approach zero. The smooth transition is defined by
the *Gradient Width* parameter.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/mesh_to_density_grid.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/operations/mesh_to_density_grid.html)
