---
title: "Deactivate Voxels Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/operations/deactivate_voxels.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/deactivate_voxels.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/deactivate_voxels.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Deactivate Voxels
Reference anchor: `bpy.types.GeometryNodeGridDeactivateVoxels`. ^rst-af0f98db8e7009e1

# Deactivate Voxels Node

Section anchor. ^rst-8de5131222ada723

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGridDeactivateVoxels.webp).
> Figure option: :align: right
> Figure option: :alt: Deactivate Voxels node.
The *Deactivate Voxels* node deactivates any active voxels or tiles of a grid where the *Selection*
field is *true*. The *Selection* field is evaluated at every voxel and tile position of the input
grid.

If *Set Background Value* is enabled the value of deactivated voxels is reset to the grid background
value. Otherwise the values of the output grid are unchanged, only the active state is changed.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Grid**
A grid whose voxels will be deactivated based on the *Selection* field.

**Selection**
Boolean field defining which voxels to deactivate.

**Set Background Value**
If enabled all deactivated voxels will be set to the background value of the grid.

**Note**
Inactive voxels are usually invisible but still have values assigned, which can be accessed
by sampling from the grid. To avoid unexpected behavior the value of deactivated voxels is
reset to the background value by default.

## Outputs

Section anchor. ^rst-0a9edfd3162e9a80

**Grid**
The resulting grid after voxels and tiles have been deactivated.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/deactivate_voxels.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/operations/deactivate_voxels.html)
