---
title: "Poly Build"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/tools/poly_build.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/tools/poly_build.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/tools/poly_build.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.polybuild`. ^rst-ffdb2cdfefc19596

Reference anchor: `tool-mesh-poly-build`. ^rst-e376bb89f93dfad9

# Poly Build

Section anchor. ^rst-0577027e7472d282

**UI reference**
:Mode:      Edit Mode
:Tool:      **Toolbar → Poly Build**
*Poly Build* combines several mesh editing tools into one, letting you work more quickly.
It's especially useful for retopology.

## Tool Settings

Section anchor. ^rst-be4a904af9dc16bb

**Create Quads**
When creating a new triangle that shares an edge with an existing one,
automatically [dissolves](../editing/mesh/delete.md#^rst-3a4ebc6198a62896) this edge so you're left with a quad.

## Controls

Section anchor. ^rst-a3871b1b8838b78d

**Adding Geometry **Ctrl-LMB****
Creates a new vertex at the mouse cursor, then creates a triangle using this new vertex
and the nearest existing edge. If the existing edge already has two neighboring faces,
instead creates a new edge using the new vertex and the nearest existing vertex.
Holding **Ctrl** will preview the result in blue.
**Deleting Geometry **Shift-LMB****
Dissolves the vertex/deletes the face under the mouse cursor.
Holding **Shift** will highlight the target element in red.
**Moving Vertices **LMB****
You can move a vertex by dragging it.
**Extruding Edges **LMB****
You can [extrude](../editing/edge/extrude_edges.md) an edge into a quad by dragging it.

**Tip**
It is useful to enable [Snapping](../../../editors/3dview/controls/snapping.md) and
[bpy.types.ToolSettings.use_mesh_automerge](tool_settings.md#^rst-79fa4edb9e405987) while tweaking vertices to combine them.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/tools/poly_build.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/tools/poly_build.html)
