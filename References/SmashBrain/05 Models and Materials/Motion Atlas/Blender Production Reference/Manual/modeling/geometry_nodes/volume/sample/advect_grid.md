---
title: "Advect Grid Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/volume/sample/advect_grid.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/sample/advect_grid.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/sample/advect_grid.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Advect Grid
Reference anchor: `bpy.types.GeometryNodeGridAdvect`. ^rst-3fdeee9db858fe62

# Advect Grid Node

Section anchor. ^rst-16bd193010d65a01

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGridAdvect.webp).
> Figure option: :align: right
> Figure option: :alt: Advect Grid node.
The *Advect Grid* node moves voxel values through a velocity field over time
using numerical integration. This operation is called *advection* and is
commonly used in fluid, smoke, and motion simulation systems to evolve
quantities such as density, temperature, or color according to a flow field.

The node supports multiple integration schemes that trade off between speed,
accuracy, and numerical stability. It can be used for both scalar and vector
grids, provided the voxel size is uniform across the domain.

Advection is conceptually equivalent to tracing each voxel backward through the
velocity field by a small time step, sampling the grid value from the previous
location, and assigning that value to the current voxel.

## Inputs

Section anchor. ^rst-3c913407e636edd1

**Grid**
The input grid to advect. Must have a uniform voxel scale.

**Velocity**
The vector grid defining the flow direction and magnitude at each voxel.
The *Velocity* field determines how grid values are transported through
space.

**Time Step**
The time step used for advection, in seconds.
Larger values result in faster motion but may reduce accuracy or stability.

**Integration Scheme**
The numerical integration method used to trace voxel positions through the
velocity field:

**:Semi-Lagrangian:**
First-order semi-Lagrangian integration. Fastest and most stable but
introduces noticeable numerical diffusion (blurring).
**:Midpoint:**
Second-order midpoint integration. Balances speed and accuracy, suitable
for most cases.
**:Runge-Kutta 3:**
Third-order Runge-Kutta integration. Provides higher accuracy with
moderate computational cost.
**:Runge-Kutta 4:**
Fourth-order Runge-Kutta integration. Highest accuracy single-step
scheme, ideal for detailed simulations but slower to compute.
**:MacCormack:**
MacCormack scheme with implicit diffusion control. Reduces numerical
dissipation while maintaining stability.
**:BFECC:**
Back and Forth Error Compensation and Correction. An advanced scheme that
minimizes dissipation and maintains sharper features.

**Limiter**
The limiting strategy used to reduce overshoot or undershoot artifacts
in high-order advection schemes:

**:None:**
No limiting applied. Fastest but can introduce artifacts in regions with
steep gradients.
**:Clamp:**
Clamps values to the range of the original neighborhood, preventing
overshooting and undershooting while preserving stability.
**:Revert:**
Reverts to first-order integration in cases where clamping would be
necessary. More conservative and stable than clamping alone.

## Properties

Section anchor. ^rst-feff926782f588e5

**Data Type**
The type of data stored in the grid (e.g. *Float*, *Integer*, *Vector*).
Determines the kind of field being advected.

## Outputs

Section anchor. ^rst-ba81175fea78d2ac

**Grid**
The resulting grid after advection. Each voxel value has been transported
according to the specified velocity field and integration scheme.
The result represents the grid state after the given *Time Step* has elapsed.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/volume/sample/advect_grid.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/volume/sample/advect_grid.html)
