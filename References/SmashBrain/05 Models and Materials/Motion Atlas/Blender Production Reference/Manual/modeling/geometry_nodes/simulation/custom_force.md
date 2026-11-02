---
title: "Custom Force"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/simulation/custom_force.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/simulation/custom_force.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/simulation/custom_force.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Custom Force
# Custom Force

Section anchor. ^rst-bca5b4b614f7bf3e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCustomForce.webp).
> Figure option: :align: right
> Figure option: :alt: Custom Force node.
Apply a custom force to simulated geometry.

## Inputs

Section anchor. ^rst-086eab58d87b4f80

**Mode**
How the force field is defined.

**:Field:**
Define the force with a vector field and transformation spaces.

Transformation spaces can be:

**:Custom Space:**
Defined by a matrix input.
**:World Space:**
Common world space.
**:Object Space:**
Transform of a given object.

**:Closure:**
Compute the force vectors with a closure during the time step.

**Selection **Field****
Selection of points that the force is applied to.

**Force **Field****
The force vector at each point, defined in *Force Space*.

**Geometry Space **Field****
The space the geometry is transformed to before the field is evaluated.

**Force Space **Field****
The space in which the output vector is computed.

**Closure **Closure****
A closure that computes the force field on demand.

It has a *Geometry* input and output, receiving the geometry to which the force is applied.
The output geometry may be modified, but any changes are temporary and only used during field
evaluation. The input geometry is in simulation space.

It receives a *To World Transform* matrix which transforms from simulation space to world space.

The closure must output a *Selection* boolean field defining the points to which force is applied
as well as a *Force* vector field which defines the actual force vectors in simulation space.

**Filter**
Comma-separated list of tags to limit the effect of the force. The force is only applied to
geometries that have at least one matching tag.

## Outputs

Section anchor. ^rst-57cd825442e82772

**Force**
Resulting effector bundle that should be stored in the simulation world.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/simulation/custom_force.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/simulation/custom_force.html)
