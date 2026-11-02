---
title: "Volume to Mesh Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/operations/volume_to_mesh.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/volume_to_mesh.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/volume_to_mesh.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Volume to Mesh
Reference anchor: `bpy.types.GeometryNodeVolumeToMesh`. ^rst-e9e26538c44e2472

# Volume to Mesh Node

Section anchor. ^rst-62f28c874f0d4bd0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeVolumeToMesh.webp).
> Figure option: :align: center
> Figure option: :alt: The Volume to Mesh node.
The *Volume to Mesh* node generates a mesh on the "surface" of a volume.
The surface is defined by a threshold value.
All voxels with a larger value than the threshold are considered to be inside.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Volume**
The volume geometry to convert.

**Resolution Mode**
Mode for how the resolution of the final mesh is controlled.

**:Grid:**
This makes the resolution dependent on the resolution of the grid that is converted.
Higher resolution grids result in a higher resolution mesh.
In many cases, that is the most efficient mode.
**:Voxel Amount:**
Specifies the approximate resolution of the final mesh.
The voxel size is adapted to the size of the entire volume.
**:Voxel Size:**
Use a fixed resolution that does not change when the volume changes.

**Note**
This option applies individually for every grid in the input geometry.

**Voxel Amount**
Specifies the approximate resolution of the final mesh.
The voxel size is adapted to the size of the entire volume.

**Voxel Size**
Use a fixed resolution that does not change when the volume changes.

**Threshold**
Voxels with a larger value are considered to be inside the mesh.
The mesh will be generated on the boundary of inside and outside voxels.
This is also called "iso value".

**Adaptivity**
Reduces the final face count by simplifying geometry where detail is not needed.
This is similar to decimating the final to reduce resolution where it is not needed.

## Outputs

Section anchor. ^rst-7bb5cd4d1df8b1e3

**Mesh**
The generated mesh geometry.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/volume_to_mesh.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/operations/volume_to_mesh.html)
