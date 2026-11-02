---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/selecting/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-8c2052feef70bd4b

This section describes the various tools for selecting mesh elements.

**See also**
The [Selecting](../../../interface/selecting.md) page contains information about selecting in general.

Reference anchor: `bpy.types.ToolSettings.mesh_select_mode`. ^rst-62d87789d63347fb

Reference anchor: `bpy.ops.mesh.select_mode`. ^rst-588c32dd7afc976b

## Selection Modes

Section anchor. ^rst-8e6e0b77d3098b72

**UI reference**
:Mode:      Edit Mode
:Menu:      **3D Viewport Header → Select Mode**
:Shortcut:  **1**, **2**, **3**
(**Shift** [Multiple Selection Modes](introduction.md#^rst-ba6c0491192de281),
**Ctrl** [Expand/Contract Selection](introduction.md#^rst-9a3e4506408c5367))

In *Edit Mode*, there are three different selection modes: Vertex, Edge, and Face.
To switch to a different mode, click the button in the 3D Viewport's header or press
the shortcut key.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_introduction_mode-buttons.png).
> Figure option: :align: center
Selection mode buttons

**Vertex **1****
In this mode, vertices are shown as points. Unselected vertices are shown in black,
selected vertices in orange, and the [Active](../../../glossary/index.md#^rst-ba5d4c21c3e5957a) vertex in white.
**Edge **2****
In this mode, the vertices are not shown. Unselected edges are shown in black,
selected edges in yellow, and the active edge in white.
**Face **3****
In this mode, selected faces are shaded in orange, and the active face additionally has a
white border.

**Table — structured rows**
Table option: :widths: 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_introduction_vertex-mode-example.png).
Vertex mode example.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_introduction_edge-mode-example.png).
Edge mode example.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_introduction_face-mode-example.png).
Face mode example.

### Switching Selection Mode

Section anchor. ^rst-530e7865242de7a0

When switching modes in an "ascending" way -- from *Vertices* to *Edges* or from
*Edges* to *Faces* -- the selected elements from the old mode will only stay selected
if they form a complete element in the new mode.

For example, if all four edges of a face are selected, switching from *Edges* to *Faces*
will keep the face selected. However, any edges that do not form a complete face will be
deselected.

**Table — structured rows**
Table option: :widths: 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_introduction_edge-mode-example.png).
Selection in Edge mode.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_introduction_face-mode-switched-from-edge.png).
Switching to Face mode.

When switching in a "descending" way, on the other hand, all elements stay selected.
For example, if you selected a face and switch to *Edge* mode, all four of its edges
will be selected.

### Multiple Selection Modes

Section anchor. ^rst-ba6c0491192de281

It's possible to enable multiple modes at the same time by holding **Shift**
while switching.

Reference anchor: `modeling_meshes_selecting_switch-mode_expand-contract`. ^rst-af6aaf98f6e3cb38

### Expand/Contract Selection

Section anchor. ^rst-9a3e4506408c5367

When holding **Ctrl** while switching to a "higher" mode, the selection will be expanded,
fully including elements of the new mode that were only partially included before.

**Table — structured rows**
Table option: :widths: 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_introduction_vertex-mode-example.png).
Selection in Vertex mode.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_introduction_edge-mode-expanding-from-vertex.png).
Switching to Edge mode while holding Ctrl.

Holding **Ctrl** while switching to a "lower" mode does the opposite: it contracts the selection,
deselecting elements in the new mode that have any unselected neighbors.

## X-Ray

Section anchor. ^rst-83c37c2698aed667

The [X-Ray](../../../editors/3dview/display/shading.md#^rst-57500da9323c6f80) shading mode makes it possible to not just to see
occluded geometry, but also select it. As a side effect, it's no longer possible to select faces
by clicking anywhere on their surface; instead, click the selection dot in their center.

**Table — structured rows**
Table option: :widths: 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_introduction_limit-selection-to-visible-off.png).
X-ray enabled.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_introduction_limit-selection-to-visible-on.png).
X-ray disabled.

## Select Menu

Section anchor. ^rst-704477dcf0c7e2d1

**All **A****
Select all.
**None **Alt-A****
Select none.
**Invert **Ctrl-I****
Select the geometry that's not selected, and deselect the geometry that is.

----

**[Box Select](../../../interface/selecting.md#^rst-f42d4cf6d347da01) **B****
Interactive box selection.
**[Circle Select](../../../interface/selecting.md#^rst-d9e1d5be3d69e6f7) **C****
Interactive circle selection.
**[Lasso Select](../../../interface/selecting.md#^rst-068bcebe14fcaa6f)**
Interactive free-form selection.

----

**[Select Mirror](mirror.md) **Shift-Ctrl-M****
Flips the selection to the opposite side of the mesh.
**[Select Random](random.md)**
Selects a random group of vertices, edges, or faces, based on a percentage value.
**[Checker Deselect](checker_deselect.md)**
Deselects alternating elements relative to the active one.

----

**More/Less**
**[More](more_less.md#^rst-7e3c6d0e3b3010fa) **Ctrl-NumpadPlus****
Grows the selection to include the elements at its border.
**[Less](more_less.md#^rst-180d816ff47a2928) **Ctrl-NumpadMinus****
Shrinks the selection to exclude the elements at its border.
**[Next Active](more_less.md#^rst-c76f91a1e55c87b9) **Shift-Ctrl-NumpadPlus****
Selects the element that "logically follows" the two most recently selected ones.
**[Previous Active](more_less.md#^rst-1084a7f1cdfdd33f) **Shift-Ctrl-NumpadMinus****
Deselects the last selected element and makes the next-to-last one active again.

----

**[Select Similar](similar.md) **Shift-G****
Selects elements similar to the current selection.

**[Select All by Trait](all_by_trait.md)**
Selects geometry that meets certain undesirable conditions.

**Select Linked**
**[Linked](linked.md#^rst-38c1e0ee8d9955ca)**
Selects all elements that are connected directly or indirectly to the current selection.
**[Shortest Path](linked.md#^rst-4ee31a74dadc118b)**
Selects the elements that lie on the shortest path between the two most recently selected ones.
**[Linked Flat Faces](linked.md#^rst-7cc1e3a6ee7a5de6)**
Grows the selection to include the faces that are (approximately) coplanar with the currently
selected ones.

**Select Loops**
**[Edge Loops](loops.md#^rst-8ad77bd18a28d270)**
Selects the edges that lie in the same *edge loop* as the currently selected ones.
**[Edge Rings](loops.md#^rst-2d63f90620dc21e6)**
Selects the edges that lie in the same *edge ring* as the currently selected ones.
**[Loop Inner-Region](loops.md#^rst-12a34aad56fabe62)**
Selects the faces that are enclosed by the currently selected boundary edges.
**[Boundary of Selected](loops.md#^rst-49fb6f9dda1fd8a8)**
Replaces the current face selection by an edge selection of its boundaries.

**[Sharp Edges](sharp_edges.md)**
Selects edges at sharp corners.

**[Side of Active](side_of_active.md) **Vertex Mode****
Selects all the vertices that are (for example) to the right of the active vertex.

**[By Attribute](by_attribute.md)**
Selects the elements for which the currently active [attribute](../../geometry_nodes/attributes_reference.md) has a value of True.

## Known Issues

Section anchor. ^rst-e3a443e38cead53d

### Dense Meshes

Section anchor. ^rst-8f4f7f02034dd901

When selecting a region with *Box/Circle/Lasso Select* in a dense mesh with X-Ray disabled, not all vertices
in the region may get included due to overlapping. Should this happen, please zoom in or enable X-Ray as a workaround.

### N-Gons in Face Select Mode

Section anchor. ^rst-7416bba0083b8d18

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_introduction_face-mode-ngon-visual-problem.png).
N-gon having its selection dot inside another face.

The face selection dot in the X-Ray and Wireframe shading modes is simply placed in the center of the face,
which may not be on the face's surface in the case of concave [n-gons](../../../glossary/index.md#^rst-c760deee63cd5803). This can make it harder
to find the dot, especially if another face sits in the cavity.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/selecting/introduction.html)
