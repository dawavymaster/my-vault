---
title: "Grid Laplacian Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/sample/grid_laplacian.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/sample/grid_laplacian.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/sample/grid_laplacian.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Grid Laplacian
Reference anchor: `bpy.types.GeometryNodeGridLaplacian`. ^rst-90c0732c669ace64

# Grid Laplacian Node

Section anchor. ^rst-0af278b48dbdb29a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGridLaplacian.webp).
> Figure option: :align: right
> Figure option: :alt: Grid Laplacian node.
The *Grid Laplacian* node computes the Laplacian of a scalar voxel grid.
The Laplacian measures how a value at each voxel differs from the average
of its neighbors—essentially, how much the field "curves" or deviates locally.

Mathematically, the Laplacian is defined as the divergence of the gradient
of a scalar field. It is commonly used in physics and geometry for diffusion,
smoothing, curvature analysis, and solving partial differential equations.

For a scalar field $f(x, y, z)$, the Laplacian $\nabla^2 f$
is given by:

$$

\nabla^2 f = \nabla f =
\frac{\partial^2 f}{\partial x^2} +
\frac{\partial^2 f}{\partial y^2} +
\frac{\partial^2 f}{\partial z^2}

$$
The Laplacian is positive where the field has a local minimum (value smaller
than its surroundings) and negative where it has a local maximum (value
larger than its surroundings).

## Inputs

Section anchor. ^rst-3abad8c0b7141b5b

**Grid**
The input scalar grid on which to compute the Laplacian.
The grid must store scalar (float) values such as density, temperature,
or a signed distance field.

## Outputs

Section anchor. ^rst-1883225af93a1162

**Laplacian**
A float grid representing the Laplacian of the input field.

Each voxel contains the sum of the second derivatives of the input
field along the X, Y, and Z axes. This can be used to detect local
peaks and valleys or to drive smoothing and diffusion effects in
procedural grids.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/sample/grid_laplacian.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/sample/grid_laplacian.html)
