---
title: "Baking"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/baking.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/baking.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/baking.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Baking

Section anchor. ^rst-eea030bd8c8eb4c4

Baking allows saving and loading intermediate geometries.
Baking parts of the node tree can be used for better performance.

The data format used to store geometry data is not considered to be an import/export format.
Volume objects, however, are saved using the OpenVDB file format which can be used interoperably.

Data can be baked using two methods:

- [Bake Node](geometry/operations/bake.md) -- used to bake any portion of the node tree.
- [Simulation Zone Baking](simulation/simulation_zone.md#^rst-b03a3a867bf2c3cf) --
used to bake animations where the result of one geometry state can influence the next state.

Data is not stored to disk until the [Bake](baking.md#^rst-428d017402493ddd) operation is ran.

**Important**
- Blend-files must be saved to a disk before data can be baked.
- It's not guaranteed that data written with one Blender version can be read by another Blender version.

Reference anchor: `bpy.ops.object.geometry_node_bake_single`. ^rst-428d017402493ddd

## Bake Geometry Node

Section anchor. ^rst-c0368ba85b16a46b

Bakes the simulations and bake nodes in all modifiers for the selected objects.

**Tip**
When data is baked the number of baked frames is displayed above the simulation zone or bake nodes.

Reference anchor: `bpy.types.NodesModifierDataBlock`. ^rst-cad1e53c2398a6e9

## Data-Block References

Section anchor. ^rst-93684ba6fd658281

**UI reference**
:Editor:    Geometry Node Editor
:Panel:     **Sidebar → Node → Data-Block References**
Baked geometries that reference other data-blocks such as materials are listed here.

This panel allows changing these references after the data has been baked.

**Note**
Currently only material data-blocks are supported.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/baking.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/baking.html)
