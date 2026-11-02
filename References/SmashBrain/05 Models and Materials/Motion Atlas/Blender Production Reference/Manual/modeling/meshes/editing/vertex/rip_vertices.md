---
title: "Rip Vertices"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/vertex/rip_vertices.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/rip_vertices.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/rip_vertices.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.rip_move`. ^rst-882e364f15e72514

Reference anchor: `tool-mesh-rip_region`. ^rst-4350d34ebe1d6d07

# Rip Vertices

Section anchor. ^rst-e0724e9428fabce1

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Rip Vertices**
:Shortcut:  **V**
Cuts the mesh open along two neighboring edges of each selected vertex.
The vertices can then be moved away using the mouse to create a hole.
When they're in the desired position, press **LMB** or **Return** to
confirm. Alternatively, press **RMB** or **Esc** to leave them
at their original position (but still disconnected).

When a single vertex is selected, the cutting direction is determined
by the position of the mouse cursor. Otherwise, it's determined by
the orientation of the selected edge(s).

**Note**
*Rip Vertices* doesn't support "ripping out" entire faces from their
surroundings. Use [bpy.ops.mesh.split](../mesh/split.md#^rst-9b9bf46d33979328) instead.

**See also**
[bpy.ops.mesh.edge_split](../mesh/split.md#^rst-5dcb848373da8e30) only cuts along the selected edges,
leaving surrounding unselected edges unchanged.

## Examples

Section anchor. ^rst-95a0e476882465f6

Ripping a single vertex:

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_rip-vertices_before.png).
Mouse cursor to the right.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_rip-vertices_after.png).
Ripping results in a vertical cut.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_rip-vertices_alt-before.png).
Mouse cursor below.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_rip-vertices_alt-after.png).
Ripping results in a horizontal cut.

Ripping vertices along edges in one direction:

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_rip-vertices_edges-before.png).
Vertical edges selected.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_rip-vertices_edges-after.png).
Ripping cuts vertically regardless of mouse position.

As a less common scenario, it's also possible to cut in multiple directions:

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_rip-vertices_complexselection-before.png).
Before ripping.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_rip-vertices_complexselection-after.png).
After ripping.

Ripping multiple disjoint "islands" of vertices, however, is not supported and will result in an error.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/rip_vertices.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/vertex/rip_vertices.html)
