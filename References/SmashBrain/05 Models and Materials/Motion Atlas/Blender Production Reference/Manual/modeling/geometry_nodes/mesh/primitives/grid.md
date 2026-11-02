---
title: "Grid Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/primitives/grid.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/primitives/grid.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/primitives/grid.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Grid
Reference anchor: `bpy.types.GeometryNodeMeshGrid`. ^rst-a94b9c9ece965f9b

# Grid Node

Section anchor. ^rst-ae37c55388de09cb

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeMeshGrid.webp).
> Figure option: :align: right
> Figure option: :alt: Grid Node.
The *Grid* node generates a planar mesh on the XY plane.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Size X**
Side length of the plane in the X direction.

**Size Y**
Side length of the plane in the Y direction.

**Vertices X**
Number of vertices in the X direction.
If this is smaller than two, no mesh is generated.

**Vertices Y**
Number of vertices in the Y direction.
If this is smaller than two, no mesh is generated.

## Outputs

Section anchor. ^rst-366d8d5ae34debe0

**Mesh**
Standard geometry output.

**UV Map**
A 2D vector representing the default X/Y coordinates of the [UV Map](../../../../glossary/index.md#^rst-41c43d8f0e1a0e27) for the primitive's shape.
This can be connected to the [Store Named Attribute Node](../../attribute/store_named_attribute.md),
to be used once the Geometry Nodes Modifier get applied.
The UV map must be stored on the face corner in order to be accessed.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/primitives/grid.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/primitives/grid.html)
