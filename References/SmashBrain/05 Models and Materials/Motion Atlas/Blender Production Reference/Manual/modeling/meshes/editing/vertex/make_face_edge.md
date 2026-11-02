---
title: "New Edge/Face from Vertices"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/vertex/make_face_edge.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/make_face_edge.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/make_face_edge.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.edge_face_add`. ^rst-b26a1123f6560ccb

# New Edge/Face from Vertices

Section anchor. ^rst-05cef88777e3986f

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → New Edge/Face from Vertices**
:Shortcut:  **F**
Creates a face between the selected vertices.
If only two vertices are selected, creates an edge instead.

**See also**
- [Face Fill](../face/fill.md)
- [Grid Fill](../face/grid_fill.md)
- [Bridge Edge Loops](../edge/bridge_edge_loops.md)

## Use Cases

Section anchor. ^rst-759c276080cc63da

The operator supports the following scenarios:

### Edge from Vertices

Section anchor. ^rst-8a12b84e187ea59e

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_make-face-edge_vert-pair-before.png).
> Figure option: :width: 200px
Before.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_make-face-edge_vert-pair-after.png).
> Figure option: :width: 200px
After.

### Face from Vertices

Section anchor. ^rst-54e4241e6dc638d8

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_make-face-edge_verts-simple-before.png).
> Figure option: :width: 200px
Before.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_make-face-edge_verts-simple-after.png).
> Figure option: :width: 200px
After.

### Face from Edges

Section anchor. ^rst-264bb5ae699af77f

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_make-face-edge_edge-simple-before.png).
> Figure option: :width: 200px
Before.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_make-face-edge_edge-simple-after.png).
> Figure option: :width: 200px
After.

### Face from Vertices and Edges

Section anchor. ^rst-2e8a4c1307f1097b

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_make-face-edge_mix-simple-before.png).
> Figure option: :width: 200px
Before.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_make-face-edge_mix-simple-after.png).
> Figure option: :width: 200px
After.

### N-gon from Vertices

Section anchor. ^rst-51c189d0d585b72a

Selecting more than four vertices results in a single n-gon.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_make-face-edge_cloud-before.png).
> Figure option: :width: 200px
Before.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_make-face-edge_cloud-after.png).
> Figure option: :width: 200px
After.

### N-gon from Edges

Section anchor. ^rst-93ac03b8cf34c602

A chain of edges similarly results in an n-gon, albeit with more control over the shape of the outline.
This does not support holes; see [Face Fill](../face/fill.md) for an alternative
that does.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_make-face-edge_ngon-before.png).
> Figure option: :width: 200px
Before.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_make-face-edge_ngon-after.png).
> Figure option: :width: 200px
After.

### Patch from Edges

Section anchor. ^rst-601b625a4fd26972

If there are interior edges, Blender will create multiple faces instead of just one.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_make-face-edge_net-before.png).
> Figure option: :width: 200px
Before.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_make-face-edge_net-after.png).
> Figure option: :width: 200px
After.

### Face from Single Vertex or Edge

Section anchor. ^rst-b0ca39afcb9adfa5

If only a single vertex or edge is selected on the boundary of a hole, Blender creates a face
using the neighboring edges. In addition, only the new edge is selected afterwards,
making it possible to create another face right away.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_make-face-edge_create-boundary.png).
Selecting a vertex and pressing F twice in a row.

Reference anchor: `modeling-mesh-make-face-edge-dissolve`. ^rst-3bcfca5259996987

### Dissolve Existing Faces

Section anchor. ^rst-4ec80e2a17edc735

If multiple existing faces are selected, Blender will [Dissolve](../mesh/delete.md#^rst-a6c38ff5346ba079)
those faces, merging them into one (instead of creating a new face that overlaps them).
This works for multiple "islands" in one go.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_delete_dissolve-faces_before.png).
Before dissolving.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_delete_dissolve-faces_after.png).
After dissolving.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/make_face_edge.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/vertex/make_face_edge.html)
