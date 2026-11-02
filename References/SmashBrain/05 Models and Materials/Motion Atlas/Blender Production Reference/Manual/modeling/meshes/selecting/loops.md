---
title: "Select Loops"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/selecting/loops.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/loops.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/loops.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.loop_select`. ^rst-8ad77bd18a28d270

Reference anchor: `bpy.ops.mesh.loop_multi_select`. ^rst-2b3967af2981567f

# Select Loops

Section anchor. ^rst-76f851961235da23

Reference anchor: `bpy.ops.mesh.select_edge_loop_multi`. ^rst-ac8b9369c46f616d

## Select Edge Loops

Section anchor. ^rst-1b26db74a50144c6

**UI reference**
:Mode:      Edit Mode (Vertex or Edge select mode)
:Menu:      **Select → Select Loops → Edge Loops**
:Shortcut:  **Alt-LMB** or **Shift-Alt-LMB**
Selecting an edge with **Alt-LMB** will also select the edges that are connected to it in a
(topologically) straight line. Use **Shift-Alt-LMB** to add to the previous selection
instead of replacing it.

The resulting chain of edges is called an [edge loop](../structure.md#^rst-ee4c4d0138b49d7b)
in Blender terminology because it typically forms a closed loop around the mesh.
However, as shown below, this doesn't have to be the case.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_loops_edge-loops.png).
Selecting edge loops. The clicked edge is highlighted in green.

**Hint**
Selecting edge loops by clicking edges is also possible in the Vertex selection mode.

**Note**
When [bpy.types.PreferencesInput.use_mouse_emulate_3_button](../../../editors/preferences/input.md#^rst-73df7689932a8e71) is enabled,
the **Alt-LMB** shortcut won't work because it serves as a replacement for **MMB**.
To select edge loops in this case, double-click with **LMB** instead.

### All Boundaries

Section anchor. ^rst-8935c5e873ac4291

Running the edge loop selection on a boundary edge twice will select the whole boundary.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_loops_edge-boundary-loops.png).
First and second edge loop selection.

See also [bpy.ops.mesh.region_to_loop](loops.md#^rst-49fb6f9dda1fd8a8).

Reference anchor: `modeling-meshes-selecting-face-loops`. ^rst-9b40dfd6adbc579e

## Select Face Loops

Section anchor. ^rst-cea55adb979d4e7c

**UI reference**
:Mode:      Edit Mode (Face select mode)
:Shortcut:  **Alt-LMB** or **Shift-Alt-LMB**
In *Face* selection mode, clicking an edge with **Alt-LMB** will select the row
of faces that's perpendicular to that edge. Use **Shift-Alt-LMB** to add to the
previous selection instead of replacing it.

The resulting row of faces is called a [face loop](../structure.md#^rst-ee4c4d0138b49d7b)
in Blender terminology because it typically forms a closed loop around the mesh.
However, as shown below, this doesn't have to be the case.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_loops_face-loops.png).
Selecting face loops. The clicked edge is highlighted in green.

In Vertex selection mode, the same can be achieved using
[bpy.ops.mesh.select_edge_ring_multi](loops.md#^rst-2d63f90620dc21e6).

**Note**
When [bpy.types.PreferencesInput.use_mouse_emulate_3_button](../../../editors/preferences/input.md#^rst-73df7689932a8e71) is enabled,
the **Alt-LMB** shortcut won't work because it serves as a replacement for **MMB**.
To select face loops in this case, double-click the edge with **LMB** instead.

Reference anchor: `bpy.ops.mesh.select_edge_ring_multi`. ^rst-2d63f90620dc21e6

## Select Edge Rings

Section anchor. ^rst-74ce06f28ac7aeeb

**UI reference**
:Mode:      Edit Mode (Edge select mode)
:Menu:      **Select → Select Loops → Edge Rings**
:Shortcut:  **Ctrl-Alt-LMB** or **Shift-Ctrl-Alt-LMB**
Selecting an edge with **Ctrl-Alt-LMB** will also select the parallel edges that lie
in the face row perpendicular to the edge. Use **Shift-Ctrl-Alt-LMB** to add to the
previous selection instead of replacing it.

The resulting set of edges is called an [edge ring](../structure.md#^rst-ee4c4d0138b49d7b)
in Blender terminology because it typically forms a closed ring around the mesh.
However, as shown below, this doesn't have to be the case.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_loops_edge-ring.png).
Selecting edge rings in Edge mode. The clicked edge is highlighted in green.

This shortcut also works in Vertex selection mode, but results in a face loop selection instead:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_loops_edge-ring_vertex-mode.png).
Selecting edge rings in Vertex mode.

**Hint**
To convert an edge ring selection to a face loop, either switch to Vertex mode or
switch to Face mode while holding **Ctrl**
(see [modeling_meshes_selecting_switch-mode_expand-contract](introduction.md#^rst-af6aaf98f6e3cb38)).

Reference anchor: `bpy.ops.mesh.select_boundary_loop_multi`. ^rst-0754ba228af0f5fb

## Boundary Loops

Section anchor. ^rst-e3956f893d1b8709

**UI reference**
:Mode:      Edit Mode (Edge Select Mode)
:Menu:      **Select → Select Loops → Boundary Loops**
Selects the entire boundary loop for each selected boundary edge.

A boundary edge is an edge connected to only one face.
This operator expands the selection to include all connected boundary edges,
forming one or more continuous loops.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_loops_boundary_loops.png).
> Figure option: :width: 50%
Selecting Boundary Loops.

**Note**
At least one boundary edge must be selected to start a boundary loop selection.

### Options
**Extend**
Adds the detected boundary loops to the existing selection
instead of replacing it.

**Delimit**
Restricts how far the boundary loop selection can propagate.

- :Seam: Stops the selection at edges marked as seams.
- :Sharp: Stops the selection at edges marked as sharp.
- :N-gons: Stops the selection when encountering faces with more than four sides.
- :Inner Corners: Stops at vertices connected to more than three edges.
**:Outer Corners:**
Stops at vertices connected to exactly two edges
when those edges share a face that is not an n-gon.

Reference anchor: `bpy.ops.mesh.loop_to_region`. ^rst-12a34aad56fabe62

## Select Loop Inner-Region

Section anchor. ^rst-c58010eb545b573b

**UI reference**
:Mode:      Edit Mode (Edge select mode)
:Menu:      **Select → Select Loops → Select Loop Inner-Region**
Selects all faces that are inside the selected, closed loop of edges.
While it's possible to use this operator in the *Vertex* and *Face* selection modes,
results may be unexpected.

Note that if the selected edges do not form a closed loop,
all connected faces will be selected.

### Options

Section anchor. ^rst-d9974c4426234e42

**Select Bigger**
Select the faces outside the edge loop instead of those inside it.

### Examples

Section anchor. ^rst-4949317c84a8eda7

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_loops_inner-region1.png).
Single edge loop to region.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_loops_inner-region2.png).
Multiple edge loops.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_loops_inner-region3.png).
Holes are also supported.

Reference anchor: `bpy.ops.mesh.region_to_loop`. ^rst-49fb6f9dda1fd8a8

## Boundary of Selection

Section anchor. ^rst-cf6871f0b894ff8f

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Loops → Boundary of Selection**
Replaces the current face selection by an edge selection going around the border of
each face "island." This is essentially the opposite of [bpy.ops.mesh.loop_to_region](loops.md#^rst-12a34aad56fabe62).

This operator can be run in any selection mode. When run in Face mode,
it will automatically switch to Edge mode.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_loops_boundary-loop.png).
Before and after running Select Boundary Loop.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/loops.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/selecting/loops.html)
