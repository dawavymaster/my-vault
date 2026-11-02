---
title: "Mesh to Curve Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/operations/mesh_to_curve.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/mesh_to_curve.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/mesh_to_curve.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Mesh to Curve
Reference anchor: `bpy.types.GeometryNodeMeshToCurve`. ^rst-f2a18eb989f0a926

# Mesh to Curve Node

Section anchor. ^rst-49642f1a3acd310e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeMeshToCurve.webp).
> Figure option: :align: right
> Figure option: :alt: Mesh to Curve node.
The *Mesh to Curve* node converts a mesh into one or more curve splines.

Two different conversion modes are supported, depending on the desired output:

- **Edges**: Turns each string of connected mesh edges into a poly spline.
Whenever two or more edge strings intersect, they will be split into separate splines.
- **Faces**: Creates a cyclic spline from each mesh face. This mode is generally much faster than *Edges*,
as it parallelizes easily and can share face and corner attributes without needing to copy them.

Loose vertices are ignored -- they will not be turned into single-point splines.

Attributes, both named and unnamed ones, are transferred to the resulting splines.
If there is a `radius` attribute, it will be applied as such,
although you may find it more convenient to use the
[Set Curve Radius Node](../../curve/write/set_curve_radius.md) for this.

## Inputs

Section anchor. ^rst-35f89338c25ee025

**Mesh**
Standard mesh input.

**Selection**
A field input evaluated on the edge domain to determine whether each edge will be included in the result.

**Tip**
Using this input is more efficient than deleting parts of the geometry before or after the conversion.

## Properties

Section anchor. ^rst-e87f662c0158f8a5

**Mode**
Determines how the mesh is converted to curves:

- :Edges: Converts connected edge chains into poly splines.
- :Faces: Converts each face into a cyclic spline.

## Outputs

Section anchor. ^rst-43e488fb80f063ff

**Curve**
Generated curve.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/mesh_to_curve.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/operations/mesh_to_curve.html)
