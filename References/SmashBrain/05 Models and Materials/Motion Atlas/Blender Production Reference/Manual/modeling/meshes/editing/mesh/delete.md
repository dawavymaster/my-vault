---
title: "Deleting & Dissolving"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/delete.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/delete.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/delete.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Deleting & Dissolving

Section anchor. ^rst-c7d12e645521b3a0

Reference anchor: `bpy.ops.mesh.delete`. ^rst-3d65938bc44c192f

## Delete

Section anchor. ^rst-7197abc4d97b7742

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Delete**
:Shortcut:  **X** or **Delete**
Deletes the selected mesh elements. The following menu items are available:

**Vertices**
Deletes the selected vertices, as well as any edges and faces they are part of.
**Edges**
Deletes the selected edges, as well as any faces they are part of.
Orphaned vertices are deleted too.
**Faces**
Deletes the selected faces. Orphaned vertices and edges are deleted too.
**Only Edges & Faces**
Deletes the selected edges and faces, as well as any unselected faces that
contain a selected edge. Orphaned vertices are left behind.
**Only Faces**
Deletes the selected faces. Orphaned vertices and edges are left behind.

Reference anchor: `bpy.ops.mesh.dissolve`. ^rst-3a4ebc6198a62896

## Dissolve

Section anchor. ^rst-c73bcc746eb53c5d

*Dissolving* is different from deleting in that it keeps the surface closed
rather than leaving a hole.

Reference anchor: `bpy.ops.mesh.dissolve_verts`. ^rst-d6e2bb4359c37446

### Dissolve Vertices

Section anchor. ^rst-beadfff98c32b14f

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Delete → Dissolve Vertices**
:Shortcut:  **X**, **Delete**, or **Ctrl-X**
Deletes each selected vertex and joins its surrounding faces into one. (This often results in
[n-gons](../../../../glossary/index.md#^rst-c760deee63cd5803).)

If a vertex is part of a wire -- that is, a chain of edges that are not part of any face --
its surrounding edges are merged instead.

The [bpy.ops.screen.redo_last](../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel offers the following options:

**Face Split**
Split surrounding faces where possible so that only a triangle in their corner is merged instead of
the whole face. This reduces the size of the final "hole-filling" faces and can make them less uneven.
**Tear Boundaries**
Delete faces at the mesh boundary instead of merging them. These faces are always split,
even if *Face Split* is disabled.

**Table — structured rows**
Table option: :widths: 1 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_delete_dissolve-example-1.png).
Original mesh

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_delete_dissolve-example-2.png).
Face Split: Off

Tear Boundaries: Off

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_delete_dissolve-example-3.png).
Face Split: On

Tear Boundaries: Off

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_delete_dissolve-example-4.png).
Face Split: On/Off

Tear Boundaries: On

Reference anchor: `bpy.ops.mesh.dissolve_edges`. ^rst-f056ce464e6bc94e

### Dissolve Edges

Section anchor. ^rst-aeb2f7f118b69482

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Delete → Dissolve Edges**
:Shortcut:  **X**, **Delete**, or **Ctrl-X**
Deletes each selected edge and joins its surrounding faces into one. This is only done for edges that
have exactly two neighboring faces.

The Adjust Last Operation panel offers the following options:

**Dissolve Vertices**
Also dissolve the vertices of the selected edges, not just the edges themselves.
**Angle Threshold**
If *Dissolve Vertices* is enabled, this option allows preserving vertices at corners,
only dissolving the ones in flattish areas. Faces are considered to form a corner if
the angle between their *normals* exceeds the Angle Threshold -- that is, coplanar faces
are considered to have an angle of 0°, not 180°.
**Face Split**
Split surrounding faces where possible so that only a triangle in their corner is merged instead of
the whole face. This reduces the size of the final "hole-filling" faces and can make them less uneven.
**Preserve Quads**
Prevents vertices from being removed if doing so would break the quad structure
when dissolving the edge between two triangles.

Even if *Dissolve Vertices* is enabled, vertices shared by the two triangles
are kept so the resulting geometry remains a quad rather than collapsing
into a triangle or n-gon.

This option helps maintain clean quad topology when simplifying meshes or
removing unnecessary edges.

Reference anchor: `bpy.ops.mesh.dissolve_faces`. ^rst-a6c38ff5346ba079

### Dissolve Faces

Section anchor. ^rst-f8a1ec8e0b21b766

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Delete → Dissolve Faces**
:Shortcut:  **X**, **Delete**, **Ctrl-X**, or **F**
Merges each patch of connected faces into a single face.

**Note**
The **F** shortcut is normally used for creating faces, but when run on a selection of existing faces,
it dissolves them instead. See [modeling-mesh-make-face-edge-dissolve](../vertex/make_face_edge.md#^rst-3bcfca5259996987).

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_delete_dissolve-faces_before.png).
Before dissolving.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_delete_dissolve-faces_after.png).
After dissolving.

Reference anchor: `bpy.ops.mesh.dissolve_limited`. ^rst-b77c9668ba30452d

## Limited Dissolve

Section anchor. ^rst-3cc642699a63cae5

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Delete → Limited Dissolve**
:Shortcut:  **X** or **Delete**
Simplifies the selected geometry by dissolving vertices and edges in flattish areas.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_delete_limited-dissolve-before.png).
> Figure option: :width: 320px
Original mesh.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_delete_limited-dissolve-after.png).
> Figure option: :width: 320px
Result of Limited Dissolve.

**Max Angle**
The maximum allowed angle between faces for the surface to be considered flat (and thus eligible
for dissolving). Specifically, the angle is measured between face normals, meaning that coplanar
faces are considered to have an angle of 0°, not 180°.
**All Boundaries**
After dissolving the edges using *Max Angle*, dissolve all vertices at boundary corners --
specifically, vertices that only have two neighboring edges.
**Delimit**
Prevent merging faces that are discontinuous in some way. It's possible to activate multiple of
these options by clicking them with **Shift-LMB**.

- :Normal: Don't merge faces that have opposite
[orientations](../../../../editors/3dview/display/overlays.md#^rst-8a88d7f0abbd520f).
- :Material: Don't merge faces that have different materials.
- :Seam: Don't dissolve edges that are marked as [UV Seams](../../uv/unwrapping/seams.md).
- :Sharp: Don't dissolve edges that are marked as [Sharp](../edge/edge_data.md#^rst-c489de310315e868).
- :UVs: Don't merge faces that are disconnected in any UV map.

Reference anchor: `bpy.ops.mesh.edge_collapse`. ^rst-09c407e65729f671

## Collapse Edges & Faces

Section anchor. ^rst-ee5a5ab4ca6afff4

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Delete → Collapse Edges & Faces**
:Shortcut:  **X** or **Delete**
Collapses each patch of connected edges and faces into a single vertex.
This is useful for collapsing edge rings, for example.

**Table — structured rows**
Table option: :widths: 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_delete_collapse-before.png).
Selected edge rings.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_delete_collapse-after.png).
Edge rings collapsed.

Unlike the *Dissolve* operators, this operator doesn't create [n-gons](../../../../glossary/index.md#^rst-c760deee63cd5803)
and can add new vertices instead of only removing existing ones. In addition,
the new vertices automatically receive interpolated UV coordinates, color attributes, etc.
This makes it particularly useful for manually removing detail.

Reference anchor: `bpy.ops.mesh.delete_edgeloop`. ^rst-bffbf78b5d2629aa

## Edge Loops

Section anchor. ^rst-e6e6ae2e0c14fcf6

**UI reference**
:Mode:      Edit Mode (Vertex or Edge select modes)
:Menu:      **Mesh → Delete → Edge Loops**
:Shortcut:  **X** or **Delete**
Dissolves the selected edge loops. This is essentially the same as
[bpy.ops.mesh.dissolve_edges](delete.md#^rst-f056ce464e6bc94e), except that it selects the surrounding faces afterwards.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_delete_edge-loop-before.png).
> Figure option: :width: 320px
Selected edge loop.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_delete_edge-loop-after.png).
> Figure option: :width: 320px
Edge loop dissolved.

**Note**
In Blender terminology, an *edge loop* is any chain of connected edges --
it doesn't have to be a closed loop. See [bpy.ops.mesh.loop_select](../../selecting/loops.md#^rst-8ad77bd18a28d270).

**See also**
- [Vertex merging](merge.md)
- [Triangles to Quads](../face/triangles_quads.md)
- [Un-Subdivide](../edge/unsubdivide.md)

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/delete.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/delete.html)
