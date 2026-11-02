---
title: "Points to Volume Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/point/points_to_volume.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/points_to_volume.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/points_to_volume.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Points to Volume
Reference anchor: `bpy.types.GeometryNodePointsToVolume`. ^rst-f5245f23121caf91

# Points to Volume Node

Section anchor. ^rst-a13238f35b97825f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodePointsToVolume.webp).
> Figure option: :align: center
> Figure option: :alt: Points to Volume node.
The *Points to Volume* node generates a fog volume sphere around every point in the input geometry.
The new volume grid is named "density".

It usually makes sense to combine this node with the
[Volume to Mesh Node](../volume/operations/volume_to_mesh.md).

**Warning**
This node expects that point positions are not extremely large.
For position values of many billions, the behavior isn't guaranteed, and it may be unstable.

## Inputs

Section anchor. ^rst-da0f922a9edd5595

**Points**
Standard geometry input.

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

**Radius**
Specify the radius of the sphere generated at each point.

## Outputs

Section anchor. ^rst-43e488fb80f063ff

**Volume**
Standard geometry output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/points_to_volume.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/point/points_to_volume.html)
