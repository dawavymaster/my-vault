---
title: "Subdivide Edge-Ring"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/edge/subdivide_edge_ring.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/subdivide_edge_ring.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/subdivide_edge_ring.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.subdivide_edgering`. ^rst-91a49c0ff2c07125

# Subdivide Edge-Ring

Section anchor. ^rst-e4215b6913e3b9ef

**UI reference**
:Mode:      Edit Mode
:Panel:     **Edge → Subdivide Edge-Ring**
Subdivides an edge ring with optional interpolation.

**Note**
In Blender terminology, an *edge ring* is any series of edges that lie on a row of connected faces
and are perpendicular to the direction of that row. The row *could* form a closed loop,
but this doesn't have to be the case: it could also just be a "ribbon" instead of a "ring."

See also [bpy.ops.mesh.select_edge_ring_multi](../../selecting/loops.md#^rst-2d63f90620dc21e6).

## Options

Section anchor. ^rst-f32aef9289545e41

**Number of Cuts**
The number of edge loops to create along the edge ring.
**Interpolation**
How to place the new edge loops.

**Linear**
Place the new edge loops in a straight line.
**Blend Path**
Place the new edge loops along a Bézier spline, disregarding the surrounding surface.
**Blend Surface**
Place the new edge loop vertices along Bézier splines, taking into account the normals
of the surrounding surface.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide-edge-ring_interpolation-before.png).
Before subdividing

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide-edge-ring_interpolation-linear.png).
Linear

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide-edge-ring_interpolation-blend-path.png).
Blend Path

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide-edge-ring_interpolation-blend-surface.png).
Blend Surface

**Smoothness**
Smoothness factor for the *Blend Path* and *Blend Surface* interpolations. A value of 1 uses full
Bézier splines, while a value of 0 is essentially the same as using *Linear*.
**Profile Factor**
Strength factor for the *Profile Shape*. A negative value will shrink the edge ring in the middle,
while a positive value will inflate it.
**Profile Shape**
How to vary the thickness of the edge ring between its center and its ends.
See the [Proportional Editing](../../../../editors/3dview/controls/proportional_editing.md#^rst-337a9439ad3edb6e) page
for a description of each option.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/subdivide_edge_ring.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/edge/subdivide_edge_ring.html)
