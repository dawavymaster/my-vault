---
title: "Grid Gradient Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/sample/grid_gradient.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/sample/grid_gradient.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/sample/grid_gradient.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Grid Gradient
Reference anchor: `bpy.types.GeometryNodeGridGradient`. ^rst-05eb256666efd8f4

# Grid Gradient Node

Section anchor. ^rst-8e151998c388f69f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGridGradient.webp).
> Figure option: :align: right
> Figure option: :alt: Grid Gradient node.
The *Grid Gradient* node calculates the gradient of a scalar voxel grid.
The gradient is a vector field that describes both the direction and rate of
the steepest increase in the grid's values at each voxel.

In other words, it shows how and where the scalar quantity (such as density,
temperature, or distance) changes in 3D space. The direction of the gradient
vector points toward increasing values, and its magnitude represents how
quickly the value changes in that direction.

Mathematically, for a scalar field $f(x, y, z)$, the gradient is defined as:

$$

\nabla f =
\frac{\partial f}{\partial x} \mathbf{\hat{i}} +
\frac{\partial f}{\partial y} \mathbf{\hat{j}} +
\frac{\partial f}{\partial z} \mathbf{\hat{k}}

$$
This operation is often used in procedural modeling or simulation workflows
to derive direction fields from scalar quantities, such as computing surface
normals from a signed distance field (SDF) or determining the flow direction
in density or temperature fields.

## Inputs

Section anchor. ^rst-9e3b561ff62664ea

**Grid**
The input grid from which to compute the gradient.
The grid must contain float values, such as density or distance.

## Outputs

Section anchor. ^rst-1883225af93a1162

**Gradient**
A vector grid representing the gradient of the input field.
Each vector points toward the direction of greatest increase in the scalar
value, with its length corresponding to the rate of change.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/sample/grid_gradient.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/sample/grid_gradient.html)
