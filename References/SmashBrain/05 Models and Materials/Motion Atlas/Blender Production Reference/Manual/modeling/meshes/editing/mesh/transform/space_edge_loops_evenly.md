---
title: "Space Edge Loops Evenly"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/transform/space_edge_loops_evenly.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/space_edge_loops_evenly.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/space_edge_loops_evenly.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.space_edge_loops_evenly`. ^rst-5b122142c09b5c9b

# Space Edge Loops Evenly

Section anchor. ^rst-7ac2600299275c11

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Transform → Space Edge Loops Evenly**
Redistribute the vertices of the selected edge loops so they are spaced more
evenly along the loop while preserving its overall shape.

This is useful for improving the distribution of vertices after modeling
operations such as extrusion, subdivision, or manual editing.

## Options

Section anchor. ^rst-4d27da80ca83ab36

**Factor**
Strength of the operation.

A value of `0` leaves the mesh unchanged, while `1` fully redistributes the vertices.

**Interpolation**
Algorithm used to compute the new vertex positions.

**:Cubic:**
Uses a natural cubic spline to produce a smooth distribution that better
preserves the curvature of the loop.
**:Linear:**
Interpolates directly along the existing edges.
This is faster and preserves straight edge segments.

**Lock**
Restrict movement to the selected axes.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/space_edge_loops_evenly.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/transform/space_edge_loops_evenly.html)
