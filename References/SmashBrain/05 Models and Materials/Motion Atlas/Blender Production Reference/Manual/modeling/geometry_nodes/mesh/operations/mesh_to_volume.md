---
title: "Mesh to Volume Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/operations/mesh_to_volume.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/mesh_to_volume.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/mesh_to_volume.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Mesh to Volume
Reference anchor: `bpy.types.GeometryNodeMeshToVolume`. ^rst-477940d7a315fa52

# Mesh to Volume Node

Section anchor. ^rst-332cbc10a71a9c71

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeMeshToVolume.webp).
> Figure option: :align: right
> Figure option: :alt: Mesh to Volume node.
The *Mesh to Volume* node converts a mesh into a fog volume by generating a
scalar grid named `density`. Voxels inside the mesh are assigned the specified
density value, while voxels outside remain empty.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Mesh**
The mesh geometry used to generate the volume.

**Density**
Value of voxels inside the generated fog volume.

**Resolution Mode**
How the voxel size is specified.

**:Amount:**
Specify the approximate number of voxels along the diagonal.
**:Size:**
Specify the voxel side length. It is recommended to be careful when tweaking this value,
because small changes can have a large effect on the processing time.

**Voxel Amount **Amount****
Specify the approximate number of voxels along the diagonal.

**Voxel Size **Size****
Specify the voxel side length.

**Interior Band Width**
The maximum distance of the included voxels to the surface on the inside of the mesh.

## Outputs

Section anchor. ^rst-6d41f437e423d226

**Volume**
The generated volume geometry containing a `density` grid.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/mesh_to_volume.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/operations/mesh_to_volume.html)
