---
title: "Mesh to Volume Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/generate/mesh_to_volume.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/mesh_to_volume.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/mesh_to_volume.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Mesh to Volume
Reference anchor: `bpy.types.MeshToVolumeModifier`. ^rst-3e05993c4194de04

# Mesh to Volume Modifier

Section anchor. ^rst-e68cdbc0f2d0124a

The *Mesh to Volume* modifier generates a volume from the surface of a mesh object,
creating a new scalar grid named `density`. This is the inverse of the
[Volume to Mesh](volume_to_mesh.md) modifier.

The modifier is available on [Volume Objects](../../volumes/index.md) and
uses a separate mesh object as its source. The generated volume replaces any
existing grids on the volume object, so this modifier is typically added to an
empty volume object.

**Tip**
To copy and move the generated volume separately from the mesh object,
use a [collection instance](../../../scene_layout/object/properties/instancing/collection.md).

## Options

Section anchor. ^rst-413baf9edf874905

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_mesh-to-volume_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Mesh to Volume modifier.

**Object**
The mesh object that determines where the volume data will be generated.

**Density**
Makes the generated volume appear denser or less dense when rendering.

**Interior Band Width**
The maximum distance of the included voxels to the surface on the inside of the mesh.

**Resolution Mode**
Mode for how the voxel size is specified.

**:Voxel Amount:**
This allows setting an approximate number of voxels that will be used to represent mesh along its diagonal.
When the dimensions of the mesh changes, the voxel size will change as well.
For final rendering of animations, it's better to specify the voxel size explicitly to avoid artifacts.
**:Voxel Size:**
This allows setting the exact voxel size that will be used.
This is ideal for rendering when the voxel size should not change between frames.

## Example

Section anchor. ^rst-b201954b720b4853

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_mesh-to-volume_example.png).
> Figure option: :width: 500px
Converting Suzanne to a volume.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/mesh_to_volume.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/generate/mesh_to_volume.html)
