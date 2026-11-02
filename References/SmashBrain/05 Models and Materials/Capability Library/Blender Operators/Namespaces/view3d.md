---
title: "Blender operators — view3d"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# view3d operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.view3d.camera_background_image_add](../Operators/view3d/camera_background_image_add.md) | Add a new background image to the active camera |
| [bpy.ops.view3d.camera_background_image_remove](../Operators/view3d/camera_background_image_remove.md) | Remove a background image from the camera |
| [bpy.ops.view3d.camera_to_view](../Operators/view3d/camera_to_view.md) | Set camera view to active view |
| [bpy.ops.view3d.camera_to_view_selected](../Operators/view3d/camera_to_view_selected.md) | Move the camera so selected objects are framed |
| [bpy.ops.view3d.clear_render_border](../Operators/view3d/clear_render_border.md) | Clear the boundaries of the border render and disable border render |
| [bpy.ops.view3d.clip_border](../Operators/view3d/clip_border.md) | Set the view clipping region |
| [bpy.ops.view3d.copybuffer](../Operators/view3d/copybuffer.md) | Copy the selected objects to the internal clipboard |
| [bpy.ops.view3d.cursor3d](../Operators/view3d/cursor3d.md) | Set the location of the 3D cursor |
| [bpy.ops.view3d.dolly](../Operators/view3d/dolly.md) | Dolly in/out in the view |
| [bpy.ops.view3d.drop_world](../Operators/view3d/drop_world.md) | Drop a world into the scene |
| [bpy.ops.view3d.edit_mesh_extrude_individual_move](../Operators/view3d/edit_mesh_extrude_individual_move.md) | Extrude each individual face separately along local normals |
| [bpy.ops.view3d.edit_mesh_extrude_manifold_normal](../Operators/view3d/edit_mesh_extrude_manifold_normal.md) | Extrude manifold region along normals |
| [bpy.ops.view3d.edit_mesh_extrude_move_normal](../Operators/view3d/edit_mesh_extrude_move_normal.md) | Extrude region together along the average normal |
| [bpy.ops.view3d.edit_mesh_extrude_move_shrink_fatten](../Operators/view3d/edit_mesh_extrude_move_shrink_fatten.md) | Extrude region together along local normals |
| [bpy.ops.view3d.fly](../Operators/view3d/fly.md) | Interactively fly around the scene |
| [bpy.ops.view3d.interactive_add](../Operators/view3d/interactive_add.md) | Interactively add an object |
| [bpy.ops.view3d.localview](../Operators/view3d/localview.md) | Toggle display of selected object(s) separately and centered in view |
| [bpy.ops.view3d.localview_remove_from](../Operators/view3d/localview_remove_from.md) | Move selected objects out of local view |
| [bpy.ops.view3d.move](../Operators/view3d/move.md) | Move the view |
| [bpy.ops.view3d.navigate](../Operators/view3d/navigate.md) | Interactively navigate around the scene (uses the mode (walk/fly) preference) |
| [bpy.ops.view3d.ndof_all](../Operators/view3d/ndof_all.md) | Pan and rotate the view with the 3D mouse |
| [bpy.ops.view3d.ndof_orbit](../Operators/view3d/ndof_orbit.md) | Orbit the view using the 3D mouse |
| [bpy.ops.view3d.ndof_orbit_zoom](../Operators/view3d/ndof_orbit_zoom.md) | Orbit and zoom the view using the 3D mouse |
| [bpy.ops.view3d.ndof_pan](../Operators/view3d/ndof_pan.md) | Pan the view with the 3D mouse |
| [bpy.ops.view3d.object_as_camera](../Operators/view3d/object_as_camera.md) | Set the active object as the active camera for this view or scene |
| [bpy.ops.view3d.pastebuffer](../Operators/view3d/pastebuffer.md) | Paste objects from the internal clipboard |
| [bpy.ops.view3d.render_border](../Operators/view3d/render_border.md) | Set the boundaries of the border render and enable border render |
| [bpy.ops.view3d.rotate](../Operators/view3d/rotate.md) | Rotate the view |
| [bpy.ops.view3d.select](../Operators/view3d/select.md) | Select and activate item(s) |
| [bpy.ops.view3d.select_box](../Operators/view3d/select_box.md) | Select items using box selection |
| [bpy.ops.view3d.select_circle](../Operators/view3d/select_circle.md) | Select items using circle selection |
| [bpy.ops.view3d.select_lasso](../Operators/view3d/select_lasso.md) | Select items using lasso selection |
| [bpy.ops.view3d.snap_cursor_to_active](../Operators/view3d/snap_cursor_to_active.md) | Snap 3D cursor to the active item |
| [bpy.ops.view3d.snap_cursor_to_center](../Operators/view3d/snap_cursor_to_center.md) | Snap 3D cursor to the world origin |
| [bpy.ops.view3d.snap_cursor_to_grid](../Operators/view3d/snap_cursor_to_grid.md) | Snap 3D cursor to the nearest grid division |
| [bpy.ops.view3d.snap_cursor_to_selected](../Operators/view3d/snap_cursor_to_selected.md) | Snap 3D cursor to the middle of the selected item(s) |
| [bpy.ops.view3d.snap_selected_to_active](../Operators/view3d/snap_selected_to_active.md) | Snap selected item(s) to the active item |
| [bpy.ops.view3d.snap_selected_to_cursor](../Operators/view3d/snap_selected_to_cursor.md) | Snap selected item(s) to the 3D cursor |
| [bpy.ops.view3d.snap_selected_to_grid](../Operators/view3d/snap_selected_to_grid.md) | Snap selected item(s) to their nearest grid division |
| [bpy.ops.view3d.toggle_shading](../Operators/view3d/toggle_shading.md) | Toggle shading type in 3D viewport |
| [bpy.ops.view3d.toggle_xray](../Operators/view3d/toggle_xray.md) | Transparent scene display. Allow selecting through items |
| [bpy.ops.view3d.transform_gizmo_set](../Operators/view3d/transform_gizmo_set.md) | Set the current transform gizmo |
| [bpy.ops.view3d.view_all](../Operators/view3d/view_all.md) | View all objects in scene |
| [bpy.ops.view3d.view_axis](../Operators/view3d/view_axis.md) | Use a preset viewpoint |
| [bpy.ops.view3d.view_camera](../Operators/view3d/view_camera.md) | Toggle the camera view |
| [bpy.ops.view3d.view_center_camera](../Operators/view3d/view_center_camera.md) | Center the camera view, resizing the view to fit its bounds |
| [bpy.ops.view3d.view_center_cursor](../Operators/view3d/view_center_cursor.md) | Center the view so that the cursor is in the middle of the view |
| [bpy.ops.view3d.view_center_lock](../Operators/view3d/view_center_lock.md) | Center the view lock offset |
| [bpy.ops.view3d.view_center_pick](../Operators/view3d/view_center_pick.md) | Center the view to the Z-depth position under the mouse cursor |
| [bpy.ops.view3d.view_lock_clear](../Operators/view3d/view_lock_clear.md) | Clear all view locking |
| [bpy.ops.view3d.view_lock_to_active](../Operators/view3d/view_lock_to_active.md) | Lock the view to the active object/bone |
| [bpy.ops.view3d.view_orbit](../Operators/view3d/view_orbit.md) | Orbit the view |
| [bpy.ops.view3d.view_pan](../Operators/view3d/view_pan.md) | Pan the view in a given direction |
| [bpy.ops.view3d.view_persportho](../Operators/view3d/view_persportho.md) | Switch the current view from perspective/orthographic projection |
| [bpy.ops.view3d.view_roll](../Operators/view3d/view_roll.md) | Roll the view |
| [bpy.ops.view3d.view_selected](../Operators/view3d/view_selected.md) | Move the view to the selection center |
| [bpy.ops.view3d.walk](../Operators/view3d/walk.md) | Interactively walk around the scene |
| [bpy.ops.view3d.zoom](../Operators/view3d/zoom.md) | Zoom in/out in the view |
| [bpy.ops.view3d.zoom_border](../Operators/view3d/zoom_border.md) | Zoom in the view to the nearest object contained in the border |
| [bpy.ops.view3d.zoom_camera_1_to_1](../Operators/view3d/zoom_camera_1_to_1.md) | Match the camera to 1:1 to the render output |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.view3d.bone_select_menu` | Menu bone selection | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.view3d.object_mode_pie_or_toggle` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.view3d.ruler_add` | Add ruler | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.view3d.ruler_remove` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.view3d.select_menu` | Menu object selection | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.view3d.smoothview` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.view3d.toggle_matcap_flip` | Flip MatCap | Sparse description below four words and no parameter description at least four words; namespace row only. |
