---
title: "Grid Solve Poisson Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/operations/grid_solve_poisson.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/grid_solve_poisson.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/grid_solve_poisson.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Grid Solve Poisson
Reference anchor: `bpy.types.GeometryNodeGridSolvePoisson`. ^rst-0c07bd13f3d3ae7f

# Grid Solve Poisson Node

Section anchor. ^rst-ffe3ed1ce877eb22

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGridSolvePoisson.webp).
> Figure option: :align: right
> Figure option: :alt: Grid Solve Poisson node.
The *Grid Solve Poisson* node is an advanced math node for solving a wide range of problems in
geometry and physics simulation using 3D grids.

It solves [Poisson's equation ](https://en.wikipedia.org/wiki/Poisson%27s_equation), which relates
the value of each grid voxel to its neighbors using the
[Laplace operator ](https://en.wikipedia.org/wiki/Laplace_operator).

The Laplace operator computes the difference between a voxel and the average of its neighbors.
The node solves the *inverse* problem, reconstructing the original potential where applying the
Laplace operator produces the input grid again.

The solution to the Poisson equation is not unique, for example adding a constant to every voxel
results in the same difference from the neighborhood average (one *degree-of-freedom*). The solution
has as many degrees-of-freedom as there are boundary voxels. To fully define the solution the
*boundary conditions* at the edge of the solution space must also be specified.

The default boundary condition enforces a solution value of *zero* at the
boundary everywhere. Other modes allow enforcing custom fixed values
([Dirichlet condition ](https://en.wikipedia.org/wiki/Dirichlet_boundary_condition)),
or custom gradient values of the resulting function
([Neumann condition ](https://en.wikipedia.org/wiki/Neumann_boundary_condition)),
or a combination of both ("Mixed" boundary condition).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_volume_grid-poisson-solve-colors.png).
> Figure option: :align: center
> Figure option: :alt: 2D grid slice with input values and resulting Poisson solution.
## Inputs

Section anchor. ^rst-7b742c9237aa7672

**Grid**
"Source" values on the right-hand side of the Poisson equation. The active voxels of the grid
define the solution space.

**Warning**
The input grid must have a uniform voxel size (all components are the same).

**Max Iterations**
Maximum number of iterations the solver will use.

**Error Threshold**
Threshold below which the solution is considered valid. After each iteration the solver computes
the maximum absolute residual error of all voxels and compares it to the threshold value.

**Threshold Mode**
Defines how the *Error Threshold* is interpreted:

**:Relative:**
The error threshold is relative to the [maximum norm ](https://en.wikipedia.org/wiki/Norm_%28mathematics%29#Maximum_norm_%28special_case_of:_infinity_norm,_uniform_norm,_or_supremum_norm%29)
of the input grid, including boundary conditions. In the case that the norm is zero the
relative error is used like an absolute error threshold.
**:Absolute:**
The solution error is compared directly to the error threshold value.

**Boundary**
Mode that defines what boundary conditions to use for the solution:

**:Fixed:**
The solution must be equal to the specified *Boundary Value* at the boundary.
This is equivalent to a Dirichlet boundary condition with a custom value.
**:Gradient:**
The gradient of the solution must be equal to the specified *Boundary Gradient* at the
boundary. This is equivalent to a Neumann boundary condition with a custom vector value.
**:Mixed:**
Enforce both *Fixed* and *Gradient* conditions, using the *Boundary Factor* to mix between both.
This can be used to apply different types of boundary conditions in different regions of the
boundary.

A typical use case is to distinguish between empty (air) cells and obstacles in a fluid
simulation.

**Boundary Value **Fixed** **Mixed****
Value of the solution at boundary voxels.

**Boundary Gradient **Gradient** **Mixed****
Value of the normal components of the solution gradient at boundary voxels.

**Boundary Factor **Mixed****
Factor to mix between *Fixed* and *Gradient* boundary conditions. Factor `0` is a pure
Dirichlet condition while factor `1` is a pure Neumann condition. Values between `0` and
`1` enforce a mixture of both conditions.

**Note**
The boundary fields are evaluated only in a thin 1-voxel band around the active solution space.
Any voxel that is inactive but adjacent to an active voxel is a boundary voxel.

For *Gradient* boundary conditions only the component along the boundary face normal is used. The
vector defined by the boundary field defines +-X/Y/Z components for its active neighbors in
the respective directions.

## Outputs

Section anchor. ^rst-5ac1f1e1e8caff14

**Solution**
The solution of the Poisson equation. The grid has the same topology (active voxels) as the input
grid.

**Success**
Single value indicating whether the solver succeeded or not.

**Iterations**
Number of iterations used by the solver.

If this matches the *Max Iterations* input (and the *Success* output is `false`) then
the solver may require more iterations to compute a valid solution.

**Absolute Error**
Maximum residual error of any solution voxel.

**Relative Error**
Maximum residual error of any solution voxel, relative to the maximum norm of the input grid.

**Debug**
Various debug outputs to help investigate potential issues.

**Boundary Value**
Grid values of the evaluated *Boundary Value* input field.
**Boundary Gradient**
Grid values of the evaluated *Boundary Gradient* input field.
**Boundary Factor**
Grid values of the evaluated *Boundary Factor* input field.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/operations/grid_solve_poisson.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/operations/grid_solve_poisson.html)
