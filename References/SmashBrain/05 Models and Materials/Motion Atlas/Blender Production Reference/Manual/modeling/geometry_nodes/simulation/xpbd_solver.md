---
title: "XPBD Solver"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/simulation/xpbd_solver.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/simulation/xpbd_solver.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/simulation/xpbd_solver.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; XPBD Solver
# XPBD Solver

Section anchor. ^rst-5e2771461ff6870d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeXPBDSolver.webp).
> Figure option: :align: right
> Figure option: :alt: XPBD Solver node.
The *XPBD Solver* node provides a physics simulation system for hair, cloth, and particles.
It implements the "extended position-based dynamics" (XPBD) procedure.

This node is used in the
[Hair Dynamics](hair_dynamics.md) and
[Cloth Dynamics](cloth_dynamics.md) experimental node assets.

The node expects data to be provided in the form of *Typed Bundles* through its *World* input.
This includes both the simulated geometry components, structural constraint declarations targeting
the geometry, and external effectors such as damping and collision.

The *XPBD Solver* node is complex and intended to used inside more user-friendly assets. Full
documentation of its behavior and supported components of the *World* input can be found in the
[developer documentation ](https://developer.blender.org/docs/features/nodes/xpbd_solver/).

## Inputs

Section anchor. ^rst-fdc0005dfe786d91

**World**
Bundle of geometry, behaviors, and effectors making up the simulation. Bundles can be nested
inside each other; the world data does not have to follow any particular structure.
Geometry and effectors can be grouped into logical sub-bundles, or kept in a flat bundle.

**Delta Time**
Size of the overall time step in seconds. The step size is subdivided if a *Substeps* value
greater than 1 is used.

**Filter**
Comma-separated list of filter tags to limit which geometries are being simulated. Each geometry
may be associated with list of tags, and the solver node will only simulate geometries that have
at least one matching filter tag.

**Simulation to World**
Optional transform from object space into simulation space. This defines the space in which all
physical simulation takes place. All geometry attributes, forces, and other properties should be
transformed accordingly beforehand. Collider geometry is converted to simulation space
internally.

### Solver

Section anchor. ^rst-c24e09370f8b8819

**Substeps**
Number of substeps used by the simulation. Increasing substeps can help improve stability in some
cases, but also increases cost due to repeated collision detection.

**Constraint Iterations**
Number of iterations performed by the constraint solver to ensure all constraints are satisfied.
If the residual error is larger than 1 then increasing the constraint iterations is recommended.

**Path**
Optional output path for solver result data. If the path is not empty a new bundle is added to
the *World* output with the results of the solver step.

### Interpolation Range

Section anchor. ^rst-f7484b3e722d2af8

**Begin**
Fractional start of the substep interval. This can be used for executing an external substep
loop.

**End**
Fractional end of the substep interval. This can be used for executing an external substep
loop.

## Outputs

Section anchor. ^rst-7d6d3169fa97af27

**World**
Modified simulation data after a single time step has been applied. Geometry attributes for
positions and rotations are updated according to physical motion, external forces, and
constraints.

Additional information about the simulation result may be stored in a bundle by setting the
*Path* input. This includes a residual error value which describes the quality of the solution.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/simulation/xpbd_solver.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/simulation/xpbd_solver.html)
