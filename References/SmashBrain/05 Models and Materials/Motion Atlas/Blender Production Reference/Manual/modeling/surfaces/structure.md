---
title: "Surface Structure"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/surfaces/structure.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/structure.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/structure.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Surface Structure

Section anchor. ^rst-1b33102da8e28041

Surfaces are similar to [Curves](../curves/structure.md),
in that they use Bézier or NURBS splines to produce smooth geometry
that follows a set of control points. The main difference, of course,
is that a Curve produces a line while a Surface produces a sheet.

A Surface object can contain multiple disconnected surfaces.
The one that's selected in Edit Mode is referred to as the
"active spline."

Reference anchor: `modeling-surfaces-rows-grids`. ^rst-d18db790a9a6818c

## Control Point Grid

Section anchor. ^rst-0eb1cb83fd1d4b93

While a Surface can be compared to a mesh with a
[Subdivision Surface Modifier](../modifiers/generate/subdivision_surface.md),
it's more restrictive because the control points must be strictly arranged in a grid:
each "row" indicated by a yellow line must have the same number of
control points, and so does each "column" indicated by a pink line.
The only way to extend the surface is by
[extruding](editing/control_points.md) a complete row or column.

The [Active Spline](properties/active_spline.md) panel controls whether
the surface is cyclic (closed) in each direction of the grid, and whether Bézier
or NURBS should be used.

Reference anchor: `modeling-surfaces-weight`. ^rst-6d3c7fa38ba40227

## Weights

Section anchor. ^rst-28f777d2cc81ebd6

The shape can be further tweaked by changing the weight of individual control
points in the [Transform Panel](properties/transform_panel.md) found in the Sidebar.

The property is called *W*; while there is also one called *Weight*,
this is the [Goal Weight](properties/transform_panel.md#^rst-691da24f3e7d0422) for soft body simulations.

Reference anchor: `fig-surface-intro-weight`. ^rst-4600f772871f31fc

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_surfaces_structure_weight.png).
A control point with a higher weight pulls the surface towards it.

**Note**
If all control points have the same weight, they cancel each other out
and the surface ends up looking the same as before. The weights must be
different for there to be an effect.

Weights are necessary to achieve certain "pure" shapes like cylinders or spheres.
The [primitives](primitives.md) in the *Add* menu
have these preconfigured.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_surfaces_structure_weight-sphere.png).
Control point weights on a spherical Surface.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/structure.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/surfaces/structure.html)
