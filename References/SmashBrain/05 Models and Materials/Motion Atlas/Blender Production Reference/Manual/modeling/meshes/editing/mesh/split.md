---
title: "Split"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/split.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/split.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/split.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Split

Section anchor. ^rst-caddb39c5060f570

The *Split* menu can be accessed as a popover by pressing **Alt-M**.

These operators are about splitting meshes by disconnecting faces from each other.
For splitting faces into smaller ones, see the [Knife Topology Tool](knife_topology_tool.md)
or the [Connect Vertex Path](../vertex/connect_vertex_path.md) operator.

Reference anchor: `bpy.ops.mesh.split`. ^rst-9b9bf46d33979328

## Split Selection

Section anchor. ^rst-4a21701ef8ec7a9c

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Split → Selection**
:Shortcut:  **Y**
Cuts the mesh along the border of the selected faces. The faces can then be moved elsewhere.

This operator can also disconnect "wires" (edges that are not part of a face) from
their surroundings. However, using it on edges that *are* part of a face will simply duplicate them.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_split_selection.png).
Disconnecting inner faces from their surroundings.

**See also**
The [Separate](separate.md) operator disconnects the selection
and moves it into a new mesh object.

Reference anchor: `bpy.ops.mesh.edge_split`. ^rst-5dcb848373da8e30

## Split Faces by Edges

Section anchor. ^rst-8d3729a4fff29505

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Split → Faces by Edges**
Cuts the mesh along the selected edges. The vertices can then be pulled apart to create a hole.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_split_faces-by-edges.png).
Splitting by selected edges.

**See also**
[Rip Vertices](../vertex/rip_vertices.md) also cuts neighboring unselected edges.
## Split Faces & Edges by Vertices

Section anchor. ^rst-bbf0f63d701eb4d3

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Split → Faces & Edges by Vertices**
Cuts the mesh along *all* neighboring edges of each selected vertex. (This is different from
*Rip Vertices* which only cuts two edges per vertex.)

The vertices can then be pulled apart to create a hole.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_split_faces-and-edges-by-vertices.png).
Splitting by selected vertices.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/split.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/split.html)
