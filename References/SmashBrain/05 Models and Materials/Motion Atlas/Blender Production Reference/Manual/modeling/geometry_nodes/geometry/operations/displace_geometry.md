---
title: "Displace Geometry Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/operations/displace_geometry.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/displace_geometry.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/displace_geometry.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Displace Geometry
Reference anchor: `bpy.types.GeometryNodeDisplaceGeometry`. ^rst-39e2f1ee0f92206d

# Displace Geometry Node

Section anchor. ^rst-cb3d093465ad6f6f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeDisplaceGeometry.webp).
> Figure option: :align: right
> Figure option: :alt: Displace Geometry node.
The *Displace Geometry* node moves geometry elements along a specified direction or vector,
offsetting their positions to create deformations or surface displacements.
It can be used to apply procedural surface detail, simulate wave-like motion, or modify
shapes based on fields such as textures or vertex attributes.

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Geometry**
The input geometry to displace.

**Selection**
Determines which elements of the geometry are affected by the displacement.
Unselected elements remain unchanged.

**Strength**
The distance to move each element along the chosen offset direction or vector.

**Offset Method**
Determines how the displacement direction is defined.

- :Normal: Offsets elements along their surface normal direction.
- :Vector: Offsets elements according to a custom input vector.

**Offset Distance **Normal****
The displacement distance when using *Normal* mode.

**Offset Vector **Vector****
The displacement vector when using *Vector* mode.
The vector is normalized internally unless otherwise specified.

**Substeps**
The number of intermediate steps to divide the displacement into.
Fields, including normal and position, are re-evaluated at each substep for more stable
or accurate iterative results.

**Post Substep Process**
A [Index](../../utilities/closure/index.md)
that defines a geometry operation to apply after each substep of the displacement.
This allows additional geometry processing to be performed during the iterative displacement.

The closure has the following parameters:

  - **Geometry** -- The geometry at the current substep.
  - **Selection** -- The selected elements at that stage.
  - **Strength** -- The displacement strength for the substep.
  - **Substep Index** -- The current substep iteration number.

## Outputs

Section anchor. ^rst-57cd825442e82772

**Geometry**
The displaced geometry after applying the offset according to the specified method and parameters.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/displace_geometry.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/operations/displace_geometry.html)
