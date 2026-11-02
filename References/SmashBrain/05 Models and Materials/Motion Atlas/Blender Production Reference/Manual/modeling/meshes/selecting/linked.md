---
title: "Select Linked"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/selecting/linked.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/linked.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/linked.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Select Linked

Section anchor. ^rst-219fa9b975640056

Reference anchor: `bpy.ops.mesh.select_linked`. ^rst-38c1e0ee8d9955ca

Reference anchor: `bpy.ops.mesh.select_linked_pick`. ^rst-ed1c7feef65c5ce1

## Linked

Section anchor. ^rst-a4b7e12faad98871

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Linked → Linked**
:Shortcut:  **Ctrl-L**
Selects all the geometry that's connected directly or indirectly to the current selection.
This is often useful when a mesh has disconnected but overlapping parts,
where isolating them any other way would be tedious.

Instead of selecting an element and pressing **Ctrl-L**, it's also possible to simply
hover the mouse over an element and press **L**. Alternatively, press **Shift-L** to deselect.

The [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel has the following option:

**Delimit**
Stop expanding the selection when it reaches certain boundaries.
It's possible to activate multiple of these choices by clicking them with **Shift-LMB**.

- :Normal: Stop at faces that have an opposite
[orientation](../../../editors/3dview/display/overlays.md#^rst-8a88d7f0abbd520f).
- :Material: Stop at faces that have a different material.
- :Seam: Stop at edges that are marked as [UV Seams](../uv/unwrapping/seams.md).
- :Sharp: Stop at edges that are marked as [Sharp](../editing/edge/edge_data.md#^rst-c489de310315e868).
- :UVs: Stop at island borders in any UV map.

Reference anchor: `bpy.ops.mesh.shortest_path_select`. ^rst-4ee31a74dadc118b

Reference anchor: `bpy.ops.mesh.shortest_path_pick`. ^rst-5336bc6735b1ef6a

## Shortest Path

Section anchor. ^rst-0f25dda1d30b9a07

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Linked → Shortest Path**
:Shortcut:  **Ctrl-LMB**
Selects the geometry along the shortest path between the two most recently
selected mesh elements.

To use the shortcut, first select the starting element normally,
then select the destination element with **Ctrl-LMB**.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_linked_shortest-path.png).
Shortest paths for vertices (left) and faces (right).

### Options

Section anchor. ^rst-895e94fb0e7cd101

**Edge Tag **Edge Mode****
What to do with the selected edges:

- :Select: Simply select the edges.
- :Tag Seam: Mark the edges as [UV Seams](../uv/unwrapping/seams.md).
- :Tag Sharp: Mark the edges as [Sharp](../editing/edge/edge_data.md#^rst-c489de310315e868).
- :Tag Crease: Give the edges a [Crease](../editing/mesh/transform/basic.md#^rst-13c9bfed8e7d1d3e) value of 1.0.
- :Tag Bevel: Give the edges a [Bevel Weight](../editing/mesh/transform/basic.md#^rst-702ab421b2691316) of 1.0.
- :Tag Freestyle Edge Mark: Mark the edges as [Freestyle](../../../render/freestyle/view_layer/line_set.md#^rst-5c5278d78e390db4) edges.

**Face Stepping**
Allow diagonal paths for vertices and faces,
and [edge rings](loops.md#^rst-2d63f90620dc21e6) for edges.
**Topology Distance**
Pick the path that crosses the least edges instead of the smallest distance.
**Fill Region **Shift-Ctrl-LMB****
Select all possible shortest paths instead of just one.
**Deselected, Selected, Offset**
Options for selecting a "dashed line" of elements instead of a continuous one.
The path will contain a repeating pattern of a few unselected items followed
by a few selected ones. See also [Checker Deselect](checker_deselect.md).

Reference anchor: `bpy.ops.mesh.faces_select_linked_flat`. ^rst-7cc1e3a6ee7a5de6

## Linked Flat Faces

Section anchor. ^rst-aa7dcb7818bfa201

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Linked → Linked Flat Faces**
Grows the selection to include connected faces until a sharp corner is reached.

**Sharpness**
The maximum allowed angle between two faces for them to be considered part of
the same flat surface.
This angle is measured between the face normals, meaning that coplanar faces
have an angle of 0° (not 180°) and sharp corners have a greater angle than
dull ones (not smaller).

**Table — structured rows**
Table option: :widths: 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_linked_flat-faces_before.png).
Initial selection.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_linked_flat-faces_after.png).
After running Select Linked Flat Faces.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_linked_flat-faces_similar.png).
Comparison to **Select Similar → Normal**.

To stop the selection at edges that were manually marked as [Sharp](../editing/edge/edge_data.md#^rst-c489de310315e868),
use [bpy.ops.mesh.select_linked](linked.md#^rst-38c1e0ee8d9955ca) instead.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/linked.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/selecting/linked.html)
