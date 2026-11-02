---
title: "Selecting UVs"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/uv/selecting.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/uv/selecting.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/uv/selecting.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.ops.uv.select`. ^rst-fe0862f2716bf906

# Selecting UVs

Section anchor. ^rst-87d2aec3361c2c91

Much like the 3D Viewport, the UV Editor has selection mode buttons in the header,
as well as a *Select* menu.

Reference anchor: `bpy.types.ToolSettings.use_uv_select_sync`. ^rst-6bbc1ecc6e73a915

## Sync Selection

Section anchor. ^rst-fc7cf495e4f02efc

When enabled (the default), the UV Editor and 3D Viewport share a synchronized selection state.
Selecting components (vertices, edges, or faces) in one editor will automatically select the
corresponding elements in the other.

With *Sync Selection* enabled, all faces are visible in the UV Editor at all times,
since UV visibility follows mesh selection in the 3D Viewport.

**Viewport Selection**
Selecting a vertex, edge, or face in the 3D Viewport selects all its corresponding UV elements.
**UV Selection**
Selecting a UV will select vertices, edges and faces in the 3D viewport.

With vertex & edge selection modes it is possible for only *some* of the UV's attached to a vertex to be selected.

When disabled, only the UVs belonging to the currently selected faces in the 3D Viewport are shown.
Selections in the UV Editor are independent, allowing individual UV vertices and edges to be selected
even if they correspond to the same mesh vertex or edge. Selecting in one editor no longer affects
the other.

**Note**
Currently, only some 3D Viewport selection operations preserve per-UV selection data, including
basic picking, box, circle, and lasso selection. Other operators, such as *Select Random* or
*Select Similar*, will reset the stored UV selection, causing all UVs connected to selected mesh
elements to become selected. Support for additional operators may be added later.

**Hint**
Internally, UV selection data is stored per face corner and created on demand to avoid overhead.
Python scripts that modify mesh selections can use the API functions to synchronize or clear the
UV selection state as needed.

Reference anchor: `bpy.ops.uv.select_mode`. ^rst-ac8cd3c3fbadc610

Reference anchor: `bpy.types.ToolSettings.uv_select_mode`. ^rst-f05506a6a39102d2

## Selection Mode

Section anchor. ^rst-e67549950b99202b

- :Vertex: **1** Select vertices.
- :Edge: **2** Select edges.
- :Face: **3** Select faces.

If *Sync Selection* is enabled, you can hold **Shift** while clicking a selection mode
to activate multiple modes at the same time.

**See also**
[Mesh Selection](../../modeling/meshes/selecting/introduction.md)
Reference anchor: `bpy.types.ToolSettings.use_uv_select_island`. ^rst-9d94e1c82f52b7d3

## UV Island Selection

Section anchor. ^rst-4bd8dc2287997d5a

**UI reference**
:Mode:      Edit Mode
:Menu:      **Header → UV Island Selection**
:Shortcut:  **4**
Select contiguous groups of faces that are connected in the UV map.

Reference anchor: `bpy.types.ToolSettings.uv_sticky_select_mode`. ^rst-de300cbd39cbccf1

## Sticky Selection Mode

Section anchor. ^rst-8a6714b546ac3c3b

Options for automatically selecting additional UV vertices.

**Disabled**
Each UV vertex can be selected independently of the others.

**Shared Location**
Automatically select UV vertices that correspond to the same mesh vertex
and have the same UV coordinates.
This is the default and gives the illusion that multiple faces in a UV map
can share the same vertex; in reality, they have separate vertices that overlap.

**Shared Vertex**
Automatically select UV vertices that correspond to the same mesh vertex,
even if they have different UV coordinates.

## Select Menu

Section anchor. ^rst-18ff0444bba1248e

Reference anchor: `bpy.ops.uv.select_all`. ^rst-84447bf84bffeeb7

**All **A****
Selects all UV elements.

**None **Alt-A****
Deselects all UV elements.

**Invert **Ctrl-I****
Inverts the current selection.

**Box Select **Alt-B****
See [Box Select](../../interface/selecting.md#^rst-a9dcca8b5079732f).

**Box Select Pinned **Ctrl-B****
Like *Box Select*, but only selects [pinned](../../modeling/meshes/uv/editing.md#^rst-6ce6622e05f7d9f5) UV vertices.

**Circle Select**
See [Circle Select](../../interface/selecting.md#^rst-620302cd33112670).

**Lasso Select**
See [Lasso Select](../../interface/selecting.md#^rst-d71409a5838f4312).

**More/Less **Ctrl-NumpadPlus**, **Ctrl-NumpadMinus****
Expands/contracts the selection to/from adjacent elements.

**All by Trait**
**Tile**
See [bpy.ops.uv.select_tile](selecting.md#^rst-dca571c6920f5392).
**Pinned **Shift-P****
See [bpy.ops.uv.select_pinned](selecting.md#^rst-f85505e42cc3dc5d).
**Overlap**
See [bpy.ops.uv.select_overlap](selecting.md#^rst-496534dd9cb21255).
**Winding**
See [bpy.ops.uv.select_by_winding](selecting.md#^rst-c670a976dfdcedcb).

Reference anchor: `bpy.ops.uv.select_similar`. ^rst-81f816b31e6d0443

## Select Similar

Section anchor. ^rst-cc3086f4e0fb3bc9

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Similar**
:Shortcut:  **Shift-G**
Selects UV elements that are similar to the [Active](../../glossary/index.md#^rst-ba5d4c21c3e5957a) one in some way.
The [bpy.ops.screen.redo_last](../../interface/undo_redo.md#^rst-aef268894086f8e8) panel provides several options:

**Type**
The property to compare. Which properties are available depends on the
[Selection Mode](selecting.md#^rst-f05506a6a39102d2).

**Vertex Selection Mode**
**:Pinned:**
Selects vertices with the same [pinned](../../modeling/meshes/uv/editing.md#^rst-6ce6622e05f7d9f5) state.

**Edge Selection Mode**
**:Length:**
Selects edges with a similar length in the UV map.
**:Length 3D:**
Selects edges with a similar length in the 3D mesh.
**:Pinned:**
Selects edges with the same pinned state.

**Face Selection Mode**
**:Area:**
Selects faces with a similar area in the UV map.
**:Area 3D:**
Selects faces with a similar area in the 3D mesh.
**:Material:**
Selects faces that have the same [Material](../../render/materials/index.md).
**:Object:**
Selects faces that belong to the same object.
This is useful when multiple objects are in Edit mode at once.
**:Polygon Sides:**
Selects faces with a similar number of edges.
**:Winding:**
Selects faces that have the same orientation
(facing upwards or downwards in the UV map).

**Island Selection Mode**
**:Area:**
Selects islands with a similar area in the UV map.
**:Area 3D:**
Selects islands with a similar area in the 3D mesh.
**:Amount of Faces in Island:**
Selects islands with a similar number of faces.

**Compare**
The comparison operator.

**:Equal:**
Select elements whose value is equal.
**:Greater:**
Select elements whose value is greater or equal.
**:Less:**
Select elements whose value is less or equal.

**Threshold**
Tolerance for values that are almost, but not quite the same.
A higher threshold will select more elements.

## Select Linked

Section anchor. ^rst-2d6c6939eab9d3c3

Reference anchor: `bpy.ops.uv.select_linked`. ^rst-9fcf3b56b3db3f08

### Linked

Section anchor. ^rst-e5567bc7d5381b1d

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Linked → Linked**
:Shortcut:  **Ctrl-L**
Selects all UV elements that are connected to the currently selected ones.

This operation expands the selection to include all UVs that are part of the same
connected UV island. Connectivity is determined by shared UV edges, not by the
underlying mesh topology.

This is useful for quickly selecting an entire UV island when only a portion
of it is currently selected, such as when adjusting layout, packing, or applying
transforms to a whole island.

**Delimit**
Restricts how linked UV selection expands.

- :Seam: Stop selection across edges marked as seams.
- :Sharp: Stop selection across sharp edges.
- :Material: Stop selection across faces using different materials.

Reference anchor: `bpy.ops.uv.shortest_path_select`. ^rst-baafb39b256a682d

Reference anchor: `bpy.ops.uv.shortest_path_pick`. ^rst-ba72c6259c6d1781

### Shortest Path

Section anchor. ^rst-204f1a01ffaca5e5

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Linked → Shortest Path**
:Shortcut:  **Ctrl-LMB**
Selects all the UV elements along the shortest path between two elements:
the two selected elements when activated using the menu,
or the active one and the clicked one when activated using the shortcut.

**Face Stepping**
For vertices: allows the path to step across faces, following their diagonal
rather than their edges.

For edges: selects disconnected edges that are perpendicular to the path
(edge ring), rather than connected edges along the path (edge loop).

For faces: allows the path to go through faces that only share a vertex,
rather than an edge.

**Topology Distance**
Calculates the distance by simply counting edges rather than measuring their lengths.

**Fill Region **Shift-Ctrl-LMB****
Selects all shortest paths rather than just one.

The following settings allow selecting elements at regular intervals,
creating a "dashed line" rather than a continuous one.

**Deselected**
The number of deselected elements in the repetitive sequence.

**Selected**
The number of selected elements in the repetitive sequence.

**Offset**
The number of elements to offset the sequence by.

**See also**
Mesh edit [Select Shortest Path](../../modeling/meshes/selecting/linked.md#^rst-4ee31a74dadc118b).

## Select Split

Section anchor. ^rst-b121fee792973fbd

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Split**
:Shortcut:  **Y**
"Detaches" the selected faces so they can be moved elsewhere without affecting
their neighbors.

**Hint**
Unlike [Split Selection](../../modeling/meshes/editing/mesh/split.md) for meshes,
which physically disconnects faces, this is a pure selection operator.
In UV space, the faces were never connected to begin with;
it only seemed that way because *Sticky Selection* automatically selected the
vertices of neighboring faces. *Select Split* deselects those vertices again.

As an alternative to *Select Split*, you can set the *Sticky Selection Mode*
to *Disabled*.

## Select All by Trait

Section anchor. ^rst-9b92892534516170

Reference anchor: `bpy.ops.uv.select_tile`. ^rst-dca571c6920f5392

### Select Tile

Section anchor. ^rst-63fe2932616deec6

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select All by Trait → Tile**
Selects UV faces that lie within a specific UV tile, primarily intended for use
with [UDIM workflows](../../modeling/meshes/uv/workflows/udims.md).

The initial tile is determined by the position of the 2D Cursor.
All UV faces whose coordinates fall inside that tile are selected.

This operator is useful when working with multi-tile UV layouts, allowing you to
quickly isolate and operate on UVs assigned to a particular UDIM tile, such as for
packing, transforming, or baking textures.

To select a different tile, move the 2D Cursor to the desired tile location
and run the operator again.

Reference anchor: `bpy.ops.uv.select_pinned`. ^rst-f85505e42cc3dc5d

### Select Pinned

Section anchor. ^rst-d721a22da4d6edaf

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select All by Trait → Pinned**
:Shortcut:  **Shift-P**
Selects all pinned UVs in the UV Editor.

Pinned UVs are constrained during unwrapping and certain transform operations,
allowing them to stay fixed while other UVs are adjusted.
This operator is useful for quickly identifying or modifying pinned regions,
such as when refining UV layouts or controlling unwrap behavior.

Reference anchor: `bpy.ops.uv.select_overlap`. ^rst-496534dd9cb21255

### Select Overlap

Section anchor. ^rst-4219230d80d153a9

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select All by Trait → Overlap**
Selects all UV faces that overlap with one another in the UV Editor.
Selects the entire island when island selection mode is enabled.

Overlapping UVs share the same or partially intersecting texture space,
which can cause rendering artifacts, texture bleeding, or incorrect baking results.
This operator helps identify problematic areas in a UV layout.

It is commonly used when preparing UVs for texture baking, lightmaps,
or game engine export, where overlapping UVs are often undesirable.
Once selected, overlapping faces can be moved, scaled, or repacked
to resolve the overlap.

Reference anchor: `bpy.ops.uv.select_by_winding`. ^rst-c670a976dfdcedcb

### Select by Winding

Section anchor. ^rst-b3c8d15fb2984b8d

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select All by Trait → Winding**
Selects faces by their winding - positive or negative,
where a negative winding would mirror the content of an image displayed on the mesh.

This can be useful to detect problems when flipping the UV mapping isn't desired.

Reference anchor: `bpy.ops.uv.select_loop`. ^rst-9cd3074b9ae71eff

## Select Edge Loop

Section anchor. ^rst-aa431c9a24f3a6dd

**UI reference**
:Mode:      Edit Mode
:Shortcut:  **Alt-LMB**, or **Shift-Alt-LMB** for extending the existing selection.
Holding **Alt** while clicking an edge selects that edge and then expands the selection
as far as possible in the two directions parallel to it.
While this works for selecting edge loops that wrap around a mesh,
it also works for partial loops.

You can additionally hold **Shift** to extend the current selection
rather than replacing it.

**See also**
Mesh edit [Select Edge Loops](../../modeling/meshes/selecting/loops.md#^rst-8ad77bd18a28d270).

## Select Edge Ring

Section anchor. ^rst-8fd635fa57e6b9fe

**UI reference**
:Mode:      Edit Mode
:Shortcut:  **Ctrl-Alt-LMB**, or **Shift-Ctrl-Alt-LMB** for extending the existing selection.
Holding **Ctrl-Alt** while clicking an edge selects that edge and then expands the selection
as far as possible in the two directions perpendicular to it.
While this works for selecting edge rings that wrap around a mesh,
it also works when a complete ring does not exist.

You can additionally hold **Shift** to extend the current selection
rather than replacing it.

**See also**
Mesh edit [Select Edge Rings](../../modeling/meshes/selecting/loops.md#^rst-2d63f90620dc21e6).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/uv/selecting.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/uv/selecting.html)
