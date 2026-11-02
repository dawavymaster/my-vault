---
title: "Get Named Grid Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/read/get_named_grid.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/read/get_named_grid.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/read/get_named_grid.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Get Named Grid
Reference anchor: `bpy.types.GeometryNodeGetNamedGrid`. ^rst-798a97d6dfc6aca7

# Get Named Grid Node

Section anchor. ^rst-2ca86a96dff24a2b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGetNamedGrid.webp).
> Figure option: :align: right
> Figure option: :alt: Get Named Grid node.
The *Get Named Grid* node retrieves a specific voxel grid from a volume geometry by its name.
Each volume object can contain multiple grids (for example, *density*, *color*,
*temperature*, or *velocity*), and this node allows accessing one of them for
further processing in the node tree.

The retrieved grid can then be sampled, modified, or converted to geometry
using other grid or SDF nodes.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Volume**
The input volume geometry that contains one or more named grids.

**Name**
The name of the grid to retrieve from the volume.
The name must match an existing grid stored in the volume data block.

**Remove**
When enabled, removes the grid from the volume after it has been retrieved.
This can be useful when restructuring volume data to avoid duplication or
manage memory more efficiently.

## Properties

Section anchor. ^rst-532d9d798f62bf99

**Data Type**
The type of data stored in the grid (e.g. *Float*, *Integer*, *Boolean*, or *Vector*).
Determines both the expected data type of the *Grid* output and how it can
be used in subsequent nodes.

## Outputs

Section anchor. ^rst-bf8c7535ad208cb9

**Volume**
The resulting volume geometry after optionally removing the retrieved grid.

**Grid**
The extracted grid corresponding to the given *Name* and *Data Type*.
This grid can be passed to other nodes such as
[Sample Grid](../sample/sample_grid.md) or
[Grid to Mesh](../operations/grid_to_mesh.md)
for further manipulation or conversion.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/read/get_named_grid.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/read/get_named_grid.html)
