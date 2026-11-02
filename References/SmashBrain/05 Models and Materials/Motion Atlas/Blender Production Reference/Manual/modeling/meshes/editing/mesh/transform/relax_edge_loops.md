---
title: "Relax Edge Loops"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/transform/relax_edge_loops.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/relax_edge_loops.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/relax_edge_loops.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.relax_edge_loops`. ^rst-2643a861d5ee9d81

# Relax Edge Loops

Section anchor. ^rst-6b3273b56bbcd888

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Transform → Relax Edge Loops**
The *Relax Edge Loops* operator smooths selected edge loops by adjusting the positions
of their vertices while preserving the overall shape of the mesh.

Only separate edge loops containing two or more edges can be relaxed.
Faces must not be selected.

**Note**
The operator requires at least one separate edge loop containing two or more selected edges.
It cannot be used when faces are selected.

## Options

Section anchor. ^rst-37dbefecc55f34b2

**Iterations**
Number of times the relaxation is applied.
Higher values produce a smoother distribution of vertices.

**Space Evenly**
Distribute vertices at constant distances along the loop.

**Interpolation**
Algorithm used to compute the new vertex positions.

**:Cubic:**
Uses a natural cubic spline to produce a smooth distribution that better
preserves the curvature of the loop.
**:Linear:**
Interpolates directly along the existing edges.
This is faster and preserves straight edge segments.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/relax_edge_loops.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/transform/relax_edge_loops.html)
