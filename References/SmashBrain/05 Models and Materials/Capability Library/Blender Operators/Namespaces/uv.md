---
title: "Blender operators — uv"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# uv operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.uv.align](../Operators/uv/align.md) | Aligns selected UV vertices on a line |
| [bpy.ops.uv.align_rotation](../Operators/uv/align_rotation.md) | Align the UV island's rotation |
| [bpy.ops.uv.average_islands_scale](../Operators/uv/average_islands_scale.md) | Average the size of separate UV islands, based on their area in 3D space |
| [bpy.ops.uv.copy](../Operators/uv/copy.md) | Copy selected UV vertices |
| [bpy.ops.uv.cube_project](../Operators/uv/cube_project.md) | Project the UV vertices of the mesh over the six faces of a cube |
| [bpy.ops.uv.cursor_set](../Operators/uv/cursor_set.md) | Set 2D cursor location |
| [bpy.ops.uv.cylinder_project](../Operators/uv/cylinder_project.md) | Project the UV vertices of the mesh over the curved wall of a cylinder |
| [bpy.ops.uv.export_layout](../Operators/uv/export_layout.md) | Export UV layout to file |
| [bpy.ops.uv.follow_active_quads](../Operators/uv/follow_active_quads.md) | Follow UVs from active quads along continuous face loops |
| [bpy.ops.uv.hide](../Operators/uv/hide.md) | Hide (un)selected UV vertices |
| [bpy.ops.uv.lightmap_pack](../Operators/uv/lightmap_pack.md) | Pack each face's UVs into the UV bounds |
| [bpy.ops.uv.mark_seam](../Operators/uv/mark_seam.md) | Mark selected UV edges as seams |
| [bpy.ops.uv.minimize_stretch](../Operators/uv/minimize_stretch.md) | Reduce UV stretching by relaxing angles |
| [bpy.ops.uv.pack_islands](../Operators/uv/pack_islands.md) | Transform all islands so that they fill up the UV/UDIM space as much as possible |
| [bpy.ops.uv.paste](../Operators/uv/paste.md) | Paste selected UV vertices |
| [bpy.ops.uv.pin](../Operators/uv/pin.md) | Set/clear selected UV vertices as anchored between multiple unwrap operations |
| [bpy.ops.uv.project_from_view](../Operators/uv/project_from_view.md) | Project the UV vertices of the mesh as seen in current 3D view |
| [bpy.ops.uv.randomize_uv_transform](../Operators/uv/randomize_uv_transform.md) | Randomize the UV island's location, rotation, and scale |
| [bpy.ops.uv.remove_doubles](../Operators/uv/remove_doubles.md) | Selected UV vertices that are within a radius of each other are welded together |
| [bpy.ops.uv.reveal](../Operators/uv/reveal.md) | Reveal all hidden UV vertices |
| [bpy.ops.uv.rip](../Operators/uv/rip.md) | Rip selected vertices or a selected region |
| [bpy.ops.uv.rip_move](../Operators/uv/rip_move.md) | Unstitch UVs and move the result |
| [bpy.ops.uv.seams_from_islands](../Operators/uv/seams_from_islands.md) | Set mesh seams according to island setup in the UV editor |
| [bpy.ops.uv.select](../Operators/uv/select.md) | Select UV vertices |
| [bpy.ops.uv.select_all](../Operators/uv/select_all.md) | Change selection of all UV vertices |
| [bpy.ops.uv.select_box](../Operators/uv/select_box.md) | Select UV vertices using box selection |
| [bpy.ops.uv.select_circle](../Operators/uv/select_circle.md) | Select UV vertices using circle selection |
| [bpy.ops.uv.select_edge_ring](../Operators/uv/select_edge_ring.md) | Select an edge ring of connected UV vertices |
| [bpy.ops.uv.select_lasso](../Operators/uv/select_lasso.md) | Select UVs using lasso selection |
| [bpy.ops.uv.select_less](../Operators/uv/select_less.md) | Deselect UV vertices at the boundary of each selection region |
| [bpy.ops.uv.select_linked](../Operators/uv/select_linked.md) | Select all UV vertices linked to the active UV map |
| [bpy.ops.uv.select_linked_pick](../Operators/uv/select_linked_pick.md) | Select all UV vertices linked under the mouse |
| [bpy.ops.uv.select_loop](../Operators/uv/select_loop.md) | Select a loop of connected UV vertices |
| [bpy.ops.uv.select_mode](../Operators/uv/select_mode.md) | Change UV selection mode |
| [bpy.ops.uv.select_more](../Operators/uv/select_more.md) | Select more UV vertices connected to initial selection |
| [bpy.ops.uv.select_overlap](../Operators/uv/select_overlap.md) | Select all UV faces which overlap each other |
| [bpy.ops.uv.select_pinned](../Operators/uv/select_pinned.md) | Select all pinned UV vertices |
| [bpy.ops.uv.select_similar](../Operators/uv/select_similar.md) | Select similar UVs by property types |
| [bpy.ops.uv.select_split](../Operators/uv/select_split.md) | Select only entirely selected faces |
| [bpy.ops.uv.shortest_path_pick](../Operators/uv/shortest_path_pick.md) | Select shortest path between two selections |
| [bpy.ops.uv.shortest_path_select](../Operators/uv/shortest_path_select.md) | Selected shortest path between two vertices/edges/faces |
| [bpy.ops.uv.smart_project](../Operators/uv/smart_project.md) | Projection unwraps the selected faces of mesh objects |
| [bpy.ops.uv.snap_cursor](../Operators/uv/snap_cursor.md) | Snap cursor to target type |
| [bpy.ops.uv.snap_selected](../Operators/uv/snap_selected.md) | Snap selected UV vertices to target type |
| [bpy.ops.uv.sphere_project](../Operators/uv/sphere_project.md) | Project the UV vertices of the mesh over the curved surface of a sphere |
| [bpy.ops.uv.stitch](../Operators/uv/stitch.md) | Stitch selected UV vertices by proximity |
| [bpy.ops.uv.unwrap](../Operators/uv/unwrap.md) | Unwrap the mesh of the object being edited |
| [bpy.ops.uv.weld](../Operators/uv/weld.md) | Weld selected UV vertices together |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.uv.reset` | Reset UV projection | Sparse description below four words and no parameter description at least four words; namespace row only. |
