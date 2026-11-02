---
title: "Convex Hull"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/convex_hull.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/convex_hull.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/convex_hull.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.convex_hull`. ^rst-4b7c05dfd8dc32a2

# Convex Hull

Section anchor. ^rst-bee08fba9291fd1f

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Convex Hull**
Creates a convex hull surrounding the selected vertices.
Original edges and faces that lie on this hull may be reused.

This operator can also serve as an alternative for
[Bridge Edge Loops](../edge/bridge_edge_loops.md).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_convex-hull_example.png).
Input mesh, loose vertices, and Convex Hull result for both.

## Options

Section anchor. ^rst-f32aef9289545e41

**Delete Unused**
Removes vertices, edges, and faces that were selected, but not used as part of the hull.
Note that vertices and edges that are used
by other edges and faces not part of the selection will not be deleted.

**Use Existing Faces**
Where possible, use existing faces that lie on the hull.
This allows the hull to contain n-gons rather than just triangles and quads.

**Make Holes**
Delete edges and faces that were reused.
Useful in cases like bridging to delete faces between the existing mesh and the convex hull.

**Join Triangles**
The hull is initially generated using only triangles; this option tries to join them into quads.
Has all the same properties as the [bpy.ops.mesh.tris_convert_to_quads](../face/triangles_quads.md#^rst-e652b23212f7ada7)
operator (angle limit, compare UVs, etc.).

**Max Face Angle, Max Shape Angle, Compare**
See [bpy.ops.mesh.tris_convert_to_quads](../face/triangles_quads.md#^rst-e652b23212f7ada7).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/convex_hull.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/convex_hull.html)
