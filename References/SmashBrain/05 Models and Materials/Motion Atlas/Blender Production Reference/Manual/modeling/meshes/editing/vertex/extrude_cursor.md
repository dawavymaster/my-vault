---
title: "Extrude to Cursor or Add"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/vertex/extrude_cursor.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/extrude_cursor.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/extrude_cursor.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.dupli_extrude_cursor`. ^rst-b4e7d4d456063f3d

# Extrude to Cursor or Add

Section anchor. ^rst-17589cc1abb22b5a

**UI reference**
:Mode:      Edit Mode
:Shortcut:  **Ctrl-RMB**
Either creates a new vertex at the mouse cursor, or extrudes the selected vertices/edges
up to the mouse cursor.

If nothing is selected, pressing **Ctrl-RMB** will create a vertex at the depth of the
[3D Cursor](../../../../editors/3dview/3d_cursor.md).

If there are one or more selected vertices that are isolated (not connected to any edge or face),
pressing **Ctrl-RMB** will extrude each one into an edge. The new vertices will be placed at
the same depth from the current viewpoint as the original ones. In addition, the original vertices
will be deselected and the new ones will be selected, so that this operation can be repeated to
create chains of edges.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_extrude-cursor_vertex.png).
Extruding vertices into edges.

Finally, if there are two or more selected vertices that are connected by edges, pressing
**Ctrl-RMB** will extrude them into faces.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_extrude-cursor_quad.png).
Extruding edges into faces.

The previously selected edges will be rotated to get a smoother result. If this is not desired,
press **Shift-Ctrl-RMB** instead.

**Tip**
When extruding, use a top or side [view](../../../../editors/3dview/navigate/viewpoint.md) to
stay within a global plane. For example, using the top view will ensure that the new
vertices have the same global Z coordinate as the previous ones.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/extrude_cursor.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/vertex/extrude_cursor.html)
