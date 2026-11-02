---
title: "Edge Slide"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/edge/edge_slide.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/edge_slide.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/edge_slide.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.transform.edge_slide`. ^rst-20b3d9a7c5426d35

Reference anchor: `modeling-meshes-editing-edge-slide`. ^rst-99ca223cf5c68199

Reference anchor: `tool-mesh-edge_slide`. ^rst-08954dda77862d85

# Edge Slide

Section anchor. ^rst-be4cd6efe4bcff60

**UI reference**
:Mode:      Edit Mode
:Menu:      **Edge → Edge Slide**
:Shortcut:  **G** twice
Moves the selected edges across their neighboring faces.

**Hint**
Use [bpy.ops.mesh.loop_select](../../selecting/loops.md#^rst-8ad77bd18a28d270) to quickly select a chain of edges
that goes around the mesh.

## Usage

Section anchor. ^rst-3c2f900fffa60877

Select one or more edges, press **G** twice, move the mouse, and click **LMB** to confirm
(or **RMB** to cancel).

By default, the vertices on the selected edges all move by the same *percentage* towards their
neighbor:

**Table — structured rows**
Table option: :widths: 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_edge-slide_before.png).
Selected edges.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_edge-slide_after.png).
Repositioned edges.

In *Even* mode, the vertices instead keep the same *distance* from their neighbor.
The red dot indicates which side they look at (i.e. which neighbor they pick):

**Table — structured rows**
Table option: :widths: 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_edge-slide_even.png).
Even Mode enabled.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_edge-slide_even-flip.png).
Even Mode with Flip enabled.

## Options

Section anchor. ^rst-6b950ef9e3b4b424

While the tool is active, the *Factor* is shown at the top of the 3D Viewport and the shortcuts
are shown in the [status bar](../../../../interface/window_system/status_bar.md). After confirming
with **LMB**, the options can still be changed in the [bpy.ops.screen.redo_last](../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel.

**Factor**
Direction and amount to slide. Values of -1 and 1 move each selected edge fully towards
one of its neighbors.
**Even **E****
By default, each vertex is moved by the same percentage along the length of its edge.
Use *Even* to instead move all vertices so they're at the same absolute distance from
a neighboring vertex. (The *Factor* input is still a relative number, however.)
**Flipped **F****
Use the other neighboring vertex when *Even* is active.
**Clamp **Alt** or **C****
Prevents the edges from moving outside their neighboring faces.
**Mirror Editing**
Also slide matching edges on the other side of the mesh.
[Mesh Symmetry](../../tools/tool_settings.md#^rst-74290481f9ca7bb2) needs to be enabled for this to work.
**Correct UVs**
Corrects the UV coordinates of the moved vertices to avoid texture distortion.

**See also**
[Slide Vertices](../vertex/slide_vertices.md)

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/edge_slide.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/edge/edge_slide.html)
