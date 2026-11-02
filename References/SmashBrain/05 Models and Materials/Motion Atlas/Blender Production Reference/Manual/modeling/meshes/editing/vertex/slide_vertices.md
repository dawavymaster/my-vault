---
title: "Slide Vertices"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/vertex/slide_vertices.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/slide_vertices.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/slide_vertices.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.transform.vert_slide`. ^rst-97adcb2d3efb0ac9

Reference anchor: `tool-mesh-vertex-slide`. ^rst-1eb76940d26d4cb4

# Slide Vertices

Section anchor. ^rst-c53affd24e078105

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Slide Vertices**
:Shortcut:  **G** twice or **Shift-V**
Moves each selected vertex along one of its adjacent edges. After activating the tool,
move the mouse along the direction of the desired edge, then click **LMB**
to confirm (or **RMB** to cancel).

The following options are available in the [bpy.ops.screen.redo_last](../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel after confirming.
The ones with a shortcut can also be changed while moving -- the shortcuts and current settings are
displayed in the status bar.

**Factor**
Relative movement distance.
**Even **E****
By default, each vertex is moved by the same percentage along the length of its edge.
Use *Even* to move all vertices by the same absolute distance instead.
(The *Factor* input is still a relative number, however.)
**Flipped **F****
Move each vertex to the same absolute distance from its "opposing" vertex (on the other
end of its sliding edge). Only available when *Even* is active.
**Clamp **Alt** or **C****
When disabled, vertices are allowed to go outside the original boundaries of their edge.
**Mirror Editing**
Also slide matching vertices on the other side of the mesh.
[Mesh Symmetry](../../tools/tool_settings.md#^rst-74290481f9ca7bb2) needs to be enabled for this to work.
**Correct UVs**
Correct the UV coordinates of the moved vertices to avoid texture distortion.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_slide-vertices_example-1.png).
Vertices selected.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_slide-vertices_example-2.png).
Sliding vertices.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_vertex_slide-vertices_example-3.png).
Slide confirmed.

**See also**
[Edge Slide](../edge/edge_slide.md)

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/slide_vertices.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/vertex/slide_vertices.html)
