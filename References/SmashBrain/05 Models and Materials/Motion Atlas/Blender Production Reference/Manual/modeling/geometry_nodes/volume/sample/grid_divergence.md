---
title: "Grid Divergence Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/sample/grid_divergence.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/sample/grid_divergence.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/sample/grid_divergence.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Grid Divergence
Reference anchor: `bpy.types.GeometryNodeGridDivergence`. ^rst-65c7dae93ac52355

# Grid Divergence Node

Section anchor. ^rst-9b9ba2b4a44d5d77

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGridDivergence.webp).
> Figure option: :align: right
> Figure option: :alt: Grid Divergence node.
The *Grid Divergence* node computes the **divergence** of a vector field stored
in a voxel grid. Divergence measures how much a field is "spreading out" or
"converging" at each point, representing the net flow entering or leaving a
voxel.

A positive divergence value indicates that the field is expanding outward
from that voxel (acting as a source), while a negative value indicates that the
field is converging inward (acting as a sink). A divergence near zero means
the field is locally balanced, with equal flow in and out.

This operator is commonly used in fluid and smoke simulation workflows, where
it helps enforce incompressibility or visualize the flow behavior of vector
fields such as velocity grids.

Mathematically, for a 3D vector field $\mathbf{F} = (F_x, F_y, F_z)$,
the divergence is defined as:

$$

\nabla \cdot \mathbf{F} =
\frac{\partial F_x}{\partial x} +
\frac{\partial F_y}{\partial y} +
\frac{\partial F_z}{\partial z}

$$
## Inputs

Section anchor. ^rst-bb97939303b39d98

**Grid**
The input vector grid whose divergence will be calculated.
The grid must store 3D vector values, such as a velocity or directional
field.

## Outputs

Section anchor. ^rst-bf8c7535ad208cb9

**Divergence**
A float grid representing the divergence of the input field.

Positive values correspond to regions where vectors spread apart (sources),
while negative values represent regions where vectors converge (sinks).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/sample/grid_divergence.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/sample/grid_divergence.html)
