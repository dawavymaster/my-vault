---
title: "Blender operators — clip"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# clip operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.clip.add_marker](../Operators/clip/add_marker.md) | Place new marker at specified location |
| [bpy.ops.clip.add_marker_at_click](../Operators/clip/add_marker_at_click.md) | Place new marker at the desired (clicked) position |
| [bpy.ops.clip.add_marker_move](../Operators/clip/add_marker_move.md) | Add new marker and move it on movie |
| [bpy.ops.clip.add_marker_slide](../Operators/clip/add_marker_slide.md) | Add new marker and slide it with mouse until mouse button release |
| [bpy.ops.clip.apply_solution_scale](../Operators/clip/apply_solution_scale.md) | Apply scale on solution itself to make distance between selected tracks equals to desired |
| [bpy.ops.clip.average_tracks](../Operators/clip/average_tracks.md) | Average selected tracks into active |
| [bpy.ops.clip.bundles_to_mesh](../Operators/clip/bundles_to_mesh.md) | Create vertex cloud using coordinates of reconstructed tracks |
| [bpy.ops.clip.camera_preset_add](../Operators/clip/camera_preset_add.md) | Add or remove a Tracking Camera Intrinsics Preset |
| [bpy.ops.clip.change_frame](../Operators/clip/change_frame.md) | Interactively change the current frame number |
| [bpy.ops.clip.clean_tracks](../Operators/clip/clean_tracks.md) | Clean tracks with high error values or few frames |
| [bpy.ops.clip.clear_solution](../Operators/clip/clear_solution.md) | Clear all calculated data |
| [bpy.ops.clip.clear_track_path](../Operators/clip/clear_track_path.md) | Clear tracks after/before current position or clear the whole track |
| [bpy.ops.clip.constraint_to_fcurve](../Operators/clip/constraint_to_fcurve.md) | Create F-Curves for object which will copy object's movement caused by this constraint |
| [bpy.ops.clip.copy_tracks](../Operators/clip/copy_tracks.md) | Copy the selected tracks to the internal clipboard |
| [bpy.ops.clip.create_plane_track](../Operators/clip/create_plane_track.md) | Create new plane track out of selected point tracks |
| [bpy.ops.clip.cursor_set](../Operators/clip/cursor_set.md) | Set 2D cursor location |
| [bpy.ops.clip.delete_marker](../Operators/clip/delete_marker.md) | Delete marker for current frame from selected tracks |
| [bpy.ops.clip.delete_proxy](../Operators/clip/delete_proxy.md) | Delete movie clip proxy files from the hard drive |
| [bpy.ops.clip.detect_features](../Operators/clip/detect_features.md) | Automatically detect features and place markers to track |
| [bpy.ops.clip.disable_markers](../Operators/clip/disable_markers.md) | Disable/enable selected markers |
| [bpy.ops.clip.dopesheet_select_channel](../Operators/clip/dopesheet_select_channel.md) | Select movie tracking channel |
| [bpy.ops.clip.dopesheet_view_all](../Operators/clip/dopesheet_view_all.md) | Reset viewable area to show full keyframe range |
| [bpy.ops.clip.filter_tracks](../Operators/clip/filter_tracks.md) | Filter tracks which has weirdly looking spikes in motion curves |
| [bpy.ops.clip.frame_jump](../Operators/clip/frame_jump.md) | Jump to special frame |
| [bpy.ops.clip.graph_center_current_frame](../Operators/clip/graph_center_current_frame.md) | Scroll view so current frame would be centered |
| [bpy.ops.clip.graph_delete_curve](../Operators/clip/graph_delete_curve.md) | Delete track corresponding to the selected curve |
| [bpy.ops.clip.graph_disable_markers](../Operators/clip/graph_disable_markers.md) | Disable/enable selected markers |
| [bpy.ops.clip.graph_select](../Operators/clip/graph_select.md) | Select graph curves |
| [bpy.ops.clip.graph_select_all_markers](../Operators/clip/graph_select_all_markers.md) | Change selection of all markers of active track |
| [bpy.ops.clip.graph_select_box](../Operators/clip/graph_select_box.md) | Select curve points using box selection |
| [bpy.ops.clip.graph_view_all](../Operators/clip/graph_view_all.md) | View all curves in editor |
| [bpy.ops.clip.hide_tracks_clear](../Operators/clip/hide_tracks_clear.md) | Clear hide selected tracks |
| [bpy.ops.clip.keyframe_delete](../Operators/clip/keyframe_delete.md) | Delete a keyframe from selected tracks at current frame |
| [bpy.ops.clip.keyframe_insert](../Operators/clip/keyframe_insert.md) | Insert a keyframe to selected tracks at current frame |
| [bpy.ops.clip.lock_selection_toggle](../Operators/clip/lock_selection_toggle.md) | Toggle Lock Selection option of the current clip editor |
| [bpy.ops.clip.lock_tracks](../Operators/clip/lock_tracks.md) | Lock/unlock selected tracks |
| [bpy.ops.clip.mode_set](../Operators/clip/mode_set.md) | Set the clip interaction mode |
| [bpy.ops.clip.new_image_from_plane_marker](../Operators/clip/new_image_from_plane_marker.md) | Create new image from the content of the plane marker |
| [bpy.ops.clip.open](../Operators/clip/open.md) | Load a sequence of frames or a movie file |
| [bpy.ops.clip.paste_tracks](../Operators/clip/paste_tracks.md) | Paste tracks from the internal clipboard |
| [bpy.ops.clip.prefetch](../Operators/clip/prefetch.md) | Prefetch frames from disk for faster playback/tracking |
| [bpy.ops.clip.rebuild_proxy](../Operators/clip/rebuild_proxy.md) | Rebuild all selected proxies and timecode indices in the background |
| [bpy.ops.clip.refine_markers](../Operators/clip/refine_markers.md) | Refine selected markers positions by running the tracker from track's reference to current frame |
| [bpy.ops.clip.select](../Operators/clip/select.md) | Select tracking markers |
| [bpy.ops.clip.select_all](../Operators/clip/select_all.md) | Change selection of all tracking markers |
| [bpy.ops.clip.select_box](../Operators/clip/select_box.md) | Select markers using box selection |
| [bpy.ops.clip.select_circle](../Operators/clip/select_circle.md) | Select markers using circle selection |
| [bpy.ops.clip.select_grouped](../Operators/clip/select_grouped.md) | Select all tracks from specified group |
| [bpy.ops.clip.select_lasso](../Operators/clip/select_lasso.md) | Select markers using lasso selection |
| [bpy.ops.clip.set_axis](../Operators/clip/set_axis.md) | Set the direction of a scene axis by rotating the camera (or its parent if present). This assumes that the selected track lies on a real axis connecting it to the origin |
| [bpy.ops.clip.set_origin](../Operators/clip/set_origin.md) | Set active marker as origin by moving camera (or its parent if present) in 3D space |
| [bpy.ops.clip.set_plane](../Operators/clip/set_plane.md) | Set plane based on 3 selected bundles by moving camera (or its parent if present) in 3D space |
| [bpy.ops.clip.set_scale](../Operators/clip/set_scale.md) | Set scale of scene by scaling camera (or its parent if present) |
| [bpy.ops.clip.set_scene_frames](../Operators/clip/set_scene_frames.md) | Set scene's start and end frame to match clip's start frame and length |
| [bpy.ops.clip.set_solution_scale](../Operators/clip/set_solution_scale.md) | Set object solution scale using distance between two selected tracks |
| [bpy.ops.clip.set_solver_keyframe](../Operators/clip/set_solver_keyframe.md) | Set keyframe used by solver |
| [bpy.ops.clip.set_viewport_background](../Operators/clip/set_viewport_background.md) | Set current movie clip as a camera background in 3D Viewport (works only when a 3D Viewport is visible) |
| [bpy.ops.clip.setup_tracking_scene](../Operators/clip/setup_tracking_scene.md) | Prepare scene for compositing 3D objects into this footage |
| [bpy.ops.clip.slide_marker](../Operators/clip/slide_marker.md) | Slide marker areas |
| [bpy.ops.clip.slide_plane_marker](../Operators/clip/slide_plane_marker.md) | Slide plane marker areas |
| [bpy.ops.clip.solve_camera](../Operators/clip/solve_camera.md) | Solve camera motion from tracks |
| [bpy.ops.clip.stabilize_2d_add](../Operators/clip/stabilize_2d_add.md) | Add selected tracks to 2D translation stabilization |
| [bpy.ops.clip.stabilize_2d_remove](../Operators/clip/stabilize_2d_remove.md) | Remove selected track from translation stabilization |
| [bpy.ops.clip.stabilize_2d_rotation_add](../Operators/clip/stabilize_2d_rotation_add.md) | Add selected tracks to 2D rotation stabilization |
| [bpy.ops.clip.stabilize_2d_rotation_remove](../Operators/clip/stabilize_2d_rotation_remove.md) | Remove selected track from rotation stabilization |
| [bpy.ops.clip.stabilize_2d_rotation_select](../Operators/clip/stabilize_2d_rotation_select.md) | Select tracks which are used for rotation stabilization |
| [bpy.ops.clip.stabilize_2d_select](../Operators/clip/stabilize_2d_select.md) | Select tracks which are used for translation stabilization |
| [bpy.ops.clip.track_color_preset_add](../Operators/clip/track_color_preset_add.md) | Add or remove a Clip Track Color Preset |
| [bpy.ops.clip.track_copy_color](../Operators/clip/track_copy_color.md) | Copy color to all selected tracks |
| [bpy.ops.clip.track_markers](../Operators/clip/track_markers.md) | Track selected markers |
| [bpy.ops.clip.track_settings_as_default](../Operators/clip/track_settings_as_default.md) | Copy tracking settings from active track to default settings |
| [bpy.ops.clip.track_settings_to_track](../Operators/clip/track_settings_to_track.md) | Copy tracking settings from active track to selected tracks |
| [bpy.ops.clip.track_to_empty](../Operators/clip/track_to_empty.md) | Create an Empty object which will be copying movement of active track |
| [bpy.ops.clip.tracking_object_new](../Operators/clip/tracking_object_new.md) | Add new object for tracking |
| [bpy.ops.clip.tracking_object_remove](../Operators/clip/tracking_object_remove.md) | Remove object for tracking |
| [bpy.ops.clip.tracking_settings_preset_add](../Operators/clip/tracking_settings_preset_add.md) | Add or remove a motion tracking settings preset |
| [bpy.ops.clip.update_image_from_plane_marker](../Operators/clip/update_image_from_plane_marker.md) | Update current image used by plane marker from the content of the plane marker |
| [bpy.ops.clip.view_all](../Operators/clip/view_all.md) | View whole image with markers |
| [bpy.ops.clip.view_center_cursor](../Operators/clip/view_center_cursor.md) | Center the view so that the cursor is in the middle of the view |
| [bpy.ops.clip.view_ndof](../Operators/clip/view_ndof.md) | Use a 3D mouse device to pan/zoom the view |
| [bpy.ops.clip.view_pan](../Operators/clip/view_pan.md) | Pan the view |
| [bpy.ops.clip.view_selected](../Operators/clip/view_selected.md) | View all selected elements |
| [bpy.ops.clip.view_zoom](../Operators/clip/view_zoom.md) | Zoom in/out the view |
| [bpy.ops.clip.view_zoom_in](../Operators/clip/view_zoom_in.md) | Zoom in the view |
| [bpy.ops.clip.view_zoom_out](../Operators/clip/view_zoom_out.md) | Zoom out the view |
| [bpy.ops.clip.view_zoom_ratio](../Operators/clip/view_zoom_ratio.md) | Set the zoom ratio (based on clip size) |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.clip.delete_track` | Delete selected tracks | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.clip.graph_delete_knot` | Delete curve knots | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.clip.hide_tracks` | Hide selected tracks | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.clip.join_tracks` | Join selected tracks | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.clip.reload` | Reload clip | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.clip.set_active_clip` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
