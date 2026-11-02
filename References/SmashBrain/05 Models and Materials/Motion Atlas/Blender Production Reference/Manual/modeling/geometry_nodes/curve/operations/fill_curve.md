---
title: "Fill Curve Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/operations/fill_curve.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/fill_curve.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/fill_curve.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Fill Curve
Reference anchor: `bpy.types.GeometryNodeFillCurve`. ^rst-3278893a15d65b32

# Fill Curve Node

Section anchor. ^rst-278bfabc0957330c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeFillCurve.webp).
> Figure option: :align: right
> Figure option: :alt: Fill Curve node.
The *Fill Curve* node generates a mesh using the constrained Delaunay triangulation algorithm
with the curves as boundaries. The mesh is only generated flat with a local Z of 0.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Curve**
Standard geometry input with a curve component.

**Group ID**
Value used to group curves together.
Curves with different Group ID are treated separately.

**Mode**
The type of geometry the output consists of.

- :Triangles: The output is made up of triangles.
- :N-gons: The output is made up of n-gons.

## Outputs

Section anchor. ^rst-366d8d5ae34debe0

**Mesh**
The filled-in curves.

## Examples

Section anchor. ^rst-5187a711e3e793c1

### Customized triangulation

Section anchor. ^rst-939d6949a959b976

One or many "single point spline" can be used to customize the triangulation of the filled-in curves.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_curve_curve-fill_example_0.png).
> Figure option: :align: center
This is the default behavior of the *Fill Curve* node applied to the star primitive.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_curve_curve-fill_example_1.png).
> Figure option: :align: center
Here, a single curve point is joined to the star primitive to customize the triangulation.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_curve_curve-fill_example_2.png).
> Figure option: :align: center
Here, 300 single curve point are joined to the star primitive to customize the triangulation.

### Group ID

Section anchor. ^rst-ecefc107bd57a5f3

The following figures display diverse application of the Group ID.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/fill_curve.rst#L69).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/fill_curve.rst#L70).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/fill_curve.rst#L71).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/fill_curve.rst#L72).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/fill_curve.rst#L73).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_curve_curve-fill_group-id_0.png).
> Figure option: :align: center
> Figure option: :alt:
Here, the 4 curves share the same Group ID, resulting in 1 mesh island (default behavior).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_curve_curve-fill_group-id_1.png).
> Figure option: :align: center
Here, the 4 curves have different Group ID, resulting in 4 mesh islands.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_curve_curve-fill_group-id_2.png).
> Figure option: :align: center
Here, the 4 curves are separated into two groups based on their positions, resulting in 2 mesh islands.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/fill_curve.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/operations/fill_curve.html)
