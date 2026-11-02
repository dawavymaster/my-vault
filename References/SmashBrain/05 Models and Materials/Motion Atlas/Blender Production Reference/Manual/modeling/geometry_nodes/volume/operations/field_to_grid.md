---
title: "Field to Grid Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/operations/field_to_grid.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/field_to_grid.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/field_to_grid.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Field to Grid
Reference anchor: `bpy.types.GeometryNodeFieldToGrid`. ^rst-cfeb48f3312266eb

# Field to Grid Node

Section anchor. ^rst-786ad80cee69366b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeFieldToGrid.webp).
> Figure option: :align: right
> Figure option: :alt: Field to Grid node.
The *Field to Grid* node creates one or more new voxel grids by evaluating
geometry fields on the topology of an existing grid.
This allows generating new volumetric data (such as density, temperature,
velocity, or distance fields) directly from field inputs defined in the node
tree.

Each input field is sampled at the voxel positions of the provided topology
grid, producing a corresponding output grid that matches the same resolution,
transform, and domain.
This enables consistent evaluation of multiple attributes or procedural
quantities across the same volume structure.

## Inputs

Section anchor. ^rst-e74ada6439f09ea8

**Topology**
The reference grid whose voxel layout, resolution, and transform define
where the input fields will be evaluated.

Additional input sockets can be added for each field to be evaluated.
Each field defines a scalar or vector value to sample on the topology grid.

Fields can be added by dragging them into the blank socket area.

**Note**
When a color field is connected, it will be evaluated as a *Vector* data
type, since color grids are not currently supported.

## Properties

Section anchor. ^rst-e87f662c0158f8a5

In the properties panel, each field input can be configured individually.
This includes setting its **data type** (such as *Float*, *Vector*, or *Boolean*)
and managing the order of evaluation.
Each field input produces a corresponding output grid.

## Outputs

Section anchor. ^rst-43e488fb80f063ff

For each field input, a separate grid output is created that contains the
evaluated voxel data.
All output grids share the same topology as the input grid, ensuring that
they are aligned and compatible for further processing or combination.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/field_to_grid.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/operations/field_to_grid.html)
