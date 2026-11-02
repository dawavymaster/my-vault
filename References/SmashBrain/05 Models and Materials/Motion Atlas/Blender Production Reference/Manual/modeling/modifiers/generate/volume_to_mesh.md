---
title: "Volume to Mesh Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/generate/volume_to_mesh.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/volume_to_mesh.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/volume_to_mesh.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Volume to Mesh
Reference anchor: `bpy.types.VolumeToMeshModifier`. ^rst-5a0889e04d1f4c40

# Volume to Mesh Modifier

Section anchor. ^rst-f747cf41f5761e5e

The *Volume to Mesh* modifier generates a mesh from a volume object by converting
one of its scalar grids (such as the `density` grid) into a polygonal surface.
This is the inverse of the [Mesh to Volume](mesh_to_volume.md)
modifier.

The modifier is available on mesh objects and uses a separate volume object as its source.
The generated mesh is evaluated as part of the mesh object's geometry and updates automatically
when the source volume changes.

Only scalar grids can be converted to a mesh.

**Tip**
To copy and move the generated mesh separately from the volume object,
use a [collection instance](../../../scene_layout/object/properties/instancing/collection.md).

## Options

Section anchor. ^rst-a9237cc17d1cd679

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_volume-to-mesh_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Volume to Mesh modifier.

**Object**
The source volume object.

**Grid Name**
The name of the grid that will be converted.
This has to be a scalar grid.

**Resolution Mode**
Mode for how the resolution of the final mesh is controlled.

**Grid**
This makes the resolution dependent on the resolution of the grid that is converted.
Higher resolution grids result in a higher resolution mesh.
In many cases, that is the most efficient mode.

**Voxel Amount**
Specifies the approximate resolution of the final mesh.
The voxel size is adapted to the size of the entire volume.

**Voxel Size**
Use a fixed resolution that does not change when the volume changes.

**Threshold**
Voxels with a larger value are considered to be inside the mesh and all other voxels outside.
The mesh will be generated on the boundary of inside and outside voxels.
This is sometimes also called the "iso value".

**Adaptivity**
This is similar to decimating the final to reduce resolution where it is not needed.

**Smooth Shading**
Enables smooth shading on the generated mesh.

## Example

Section anchor. ^rst-a794e23acdefe66e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_volume-to-mesh_example.png).
> Figure option: :width: 500px
Converting a cloud-shaped volume to a mesh.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/volume_to_mesh.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/generate/volume_to_mesh.html)
