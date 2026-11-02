---
title: "Mesh Boolean Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/operations/mesh_boolean.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/mesh_boolean.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/mesh_boolean.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Mesh Boolean
Reference anchor: `bpy.types.GeometryNodeMeshBoolean`. ^rst-9056d246d906f108

# Mesh Boolean Node

Section anchor. ^rst-3d96a69f4e27b450

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeMeshBoolean.webp).
> Figure option: :align: right
> Figure option: :alt: Mesh Boolean node.
The *Mesh Boolean Node* allows you to cut, subtract, and join the geometry of two inputs.
This node offers the same operations as the [Boolean modifier](../../../modifiers/generate/booleans.md).

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Mesh 1/2**
Standard geometry input.

**Self Intersection **Exact Solver****
Correctly calculates cases when one or both operands have self-intersections.
This involves more calculations making the node slower.

**Hole Tolerant **Exact Solver****
Optimizes the Boolean output for [Non-manifold](../../../../glossary/index.md#^rst-7e4ad345ea173bd9) geometry
at the cost of increased computational time.
Because of the performance impact, this option should only be enabled
when the solver demonstrates errors with non-manifold geometry.

## Properties

Section anchor. ^rst-fe07e2dbda87b713

**Operation**
**:Intersect:**
Produce a new geometry containing only the volume inside of both geometry 1 and geometry 2.
**:Union:**
The two input meshes are joined, then any interior elements are removed.
**:Difference:**
Geometry 2 is subtracted from geometry 1 (everything outside of geometry 2 is kept).

**Solver**
Algorithm used to calculate the Boolean intersections.

**:Float:**
Uses a mathematically simple solver which offers the good performance;
however, this solver lacks support for overlapping geometry.
**:Exact:**
Uses a mathematically complex solver which offers the best results
when there are coplanar faces or other overlapping geometry;
however, this solver is much slower.
**:Manifold:**
Uses a solver that is usually fastest but only works on [Manifold](../../../../glossary/index.md#^rst-5d2b8ff9ecb7bb92) meshes,
(plus the special case of Difference with a plane).

## Output

Section anchor. ^rst-60b7e8e8c3db0b38

**Mesh**
Standard geometry output.

**Intersecting Edges **Exact Solver****
A boolean attribute field with a selection of the edges that were created where the two inputs
meet.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/mesh_boolean.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/operations/mesh_boolean.html)
