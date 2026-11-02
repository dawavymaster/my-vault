---
title: "Store Named Grid Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/write/store_named_grid.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/write/store_named_grid.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/write/store_named_grid.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Store Named Grid
Reference anchor: `bpy.types.GeometryNodeStoreNamedGrid`. ^rst-acbccd4a346efda9

# Store Named Grid Node

Section anchor. ^rst-4ab24648102b40c0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeStoreNamedGrid.webp).
> Figure option: :align: right
> Figure option: :alt: Store Named Grid node.
The *Store Named Grid* node stores a voxel grid inside a volume geometry under a specified name.
This allows multiple grids (such as *density*, *temperature*, or *velocity*) to
be contained within a single volume object and accessed later using the
[Get Named Grid](../read/get_named_grid.md) node.

If a grid with the same name already exists in the input volume, it will be replaced by the new grid.
This makes it possible to update or overwrite grids during a geometry node
evaluation, for example when generating or modifying simulation fields.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Volume**
The input volume geometry to which the grid will be added or replaced.

**Name**
The name under which the grid will be stored in the volume.
This name is used later to retrieve the grid using the *Get Named Grid*
node or in the Spreadsheet editor under the *Volume Grids* section.

**Grid**
The grid to store within the volume.
The grid must have a compatible resolution and transform with the target volume.
The grid's data type must match the node's *Data Type* property.

## Properties

Section anchor. ^rst-a33b34c065249ebd

**Data Type**
The type of data stored in the grid (e.g. *Float*, *Integer*, *Boolean*, or *Vector*).
Determines the expected data type of the *Grid* input and ensures that the
grid is stored correctly in the volume container.

## Outputs

Section anchor. ^rst-dd8fb767d710e375

**Volume**
The resulting volume geometry containing the newly stored grid.
If a grid with the same name previously existed, it is replaced with the
new one; otherwise, the grid is added as a new entry.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/write/store_named_grid.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/write/store_named_grid.html)
