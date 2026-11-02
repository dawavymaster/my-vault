---
title: "Offset Edge Slide"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/edge/offset_edge_slide.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/offset_edge_slide.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/offset_edge_slide.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.offset_edge_loops_slide`. ^rst-50433ddbc132a43b

# Offset Edge Slide

Section anchor. ^rst-00d9912a511acfc8

**UI reference**
:Mode:      Edit Mode
:Menu:      **Edge → Offset Edge Slide**
:Shortcut:  **Shift-Ctrl-R**
Creates two new edges surrounding each selected edge.

## Usage

Section anchor. ^rst-a0bb35a6ea71fdd7

1. Select one or more edges.
1. Click the menu item or press **Shift-Ctrl-R**.
1. Move the mouse to the right to increase the distance or to the left to decrease it.
    Hold **Shift** to move more slowly for better precision.

    Alternatively, type a number.
1. Press **LMB** or **Return** to confirm.

**Table — structured rows**
Table option: :widths: 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_offset-edge-slide_before.png).
Edges selected.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_offset-edge-slide_after.png).
Surrounding edges created.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_offset-edge-slide_cap.png).
*Cap Endpoint* enabled.

## Options

Section anchor. ^rst-56e3b91c929b87cf

While the tool is active, the *Factor* is shown at the top of the 3D Viewport and the shortcuts
are shown in the [status bar](../../../../interface/window_system/status_bar.md). After confirming
with **LMB**, the options can still be changed in the [bpy.ops.screen.redo_last](../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel.

**Cap Endpoint**
Creates triangles at the endpoints of each edge chain.

**Factor**
Relative distance across the surrounding faces at which to create the new edges.

**Even **E****
When enabled, the new vertices will keep an absolute distance from the edge chain or the
surrounding edges (instead of a relative distance).

**Flipped **F****
Switch between matching the shape of the edge chain or the surrounding edges when *Even*
is enabled.

**Table — structured rows**
Table option: :widths: 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_offset-edge-slide_even.png).
*Even* enabled.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_offset-edge-slide_even-flip.png).
*Even* and *Flipped* enabled.

**Clamp **Alt** or **C****
Prevents the new edges from moving outside their neighboring faces.

**Mirror Editing**
When checked, sliding the newly created edges will also slide any existing edges
on the other side of the mesh. [Mesh Symmetry](../../tools/tool_settings.md#^rst-74290481f9ca7bb2)
needs to be enabled for this to work.

**Correct UVs**
Set the [UV coordinates](../../../../editors/uv/introduction.md) of the new vertices according
to their position on the mesh. When unchecked, the newly created vertices will have the same
UV coordinates as the originally selected ones.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/offset_edge_slide.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/edge/offset_edge_slide.html)
