---
title: "Blender operators — image"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# image operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.image.add_render_slot](../Operators/image/add_render_slot.md) | Add a new render slot |
| [bpy.ops.image.change_frame](../Operators/image/change_frame.md) | Interactively change the current frame number |
| [bpy.ops.image.clear_render_border](../Operators/image/clear_render_border.md) | Clear the boundaries of the render region and disable render region |
| [bpy.ops.image.clear_render_slot](../Operators/image/clear_render_slot.md) | Clear the currently selected render slot |
| [bpy.ops.image.clipboard_copy](../Operators/image/clipboard_copy.md) | Copy the image to the clipboard |
| [bpy.ops.image.clipboard_paste](../Operators/image/clipboard_paste.md) | Paste new image from the clipboard |
| [bpy.ops.image.convert_to_mesh_plane](../Operators/image/convert_to_mesh_plane.md) | Convert selected reference images to textured mesh plane |
| [bpy.ops.image.curves_point_set](../Operators/image/curves_point_set.md) | Set black point or white point for curves |
| [bpy.ops.image.cycle_render_slot](../Operators/image/cycle_render_slot.md) | Cycle through all non-void render slots |
| [bpy.ops.image.external_edit](../Operators/image/external_edit.md) | Edit image in an external application |
| [bpy.ops.image.file_browse](../Operators/image/file_browse.md) | Open an image file browser, hold Shift to open the file, Alt to browse containing directory |
| [bpy.ops.image.flip](../Operators/image/flip.md) | Flip the image |
| [bpy.ops.image.import_as_mesh_planes](../Operators/image/import_as_mesh_planes.md) | Create mesh plane(s) from image files with the appropriate aspect ratio |
| [bpy.ops.image.invert](../Operators/image/invert.md) | Invert image's channels |
| [bpy.ops.image.match_movie_length](../Operators/image/match_movie_length.md) | Set image's user's length to the one of this video |
| [bpy.ops.image.new](../Operators/image/new.md) | Create a new image |
| [bpy.ops.image.open](../Operators/image/open.md) | Open image |
| [bpy.ops.image.pack](../Operators/image/pack.md) | Pack an image as embedded data into the .blend file |
| [bpy.ops.image.project_apply](../Operators/image/project_apply.md) | Project edited image back onto the object |
| [bpy.ops.image.project_edit](../Operators/image/project_edit.md) | Edit a snapshot of the 3D Viewport in an external image editor |
| [bpy.ops.image.read_viewlayers](../Operators/image/read_viewlayers.md) | Read all the current scene's view layers from cache, as needed |
| [bpy.ops.image.reload](../Operators/image/reload.md) | Reload current image from disk |
| [bpy.ops.image.remove_render_slot](../Operators/image/remove_render_slot.md) | Remove the current render slot |
| [bpy.ops.image.render_border](../Operators/image/render_border.md) | Set the boundaries of the render region and enable render region |
| [bpy.ops.image.replace](../Operators/image/replace.md) | Replace current image by another one from disk |
| [bpy.ops.image.resize](../Operators/image/resize.md) | Resize the image |
| [bpy.ops.image.rotate_orthogonal](../Operators/image/rotate_orthogonal.md) | Rotate the image |
| [bpy.ops.image.sample](../Operators/image/sample.md) | Use mouse to sample a color in current image |
| [bpy.ops.image.sample_line](../Operators/image/sample_line.md) | Sample a line and show it in Scope panels |
| [bpy.ops.image.save](../Operators/image/save.md) | Save the image with current name and settings |
| [bpy.ops.image.save_all_modified](../Operators/image/save_all_modified.md) | Save all modified images |
| [bpy.ops.image.save_as](../Operators/image/save_as.md) | Save the image with another name and/or settings |
| [bpy.ops.image.save_sequence](../Operators/image/save_sequence.md) | Save a sequence of images |
| [bpy.ops.image.tile_add](../Operators/image/tile_add.md) | Adds a tile to the image |
| [bpy.ops.image.tile_fill](../Operators/image/tile_fill.md) | Fill the current tile with a generated image |
| [bpy.ops.image.tile_remove](../Operators/image/tile_remove.md) | Removes a tile from the image |
| [bpy.ops.image.unpack](../Operators/image/unpack.md) | Save an image packed in the .blend file to disk |
| [bpy.ops.image.view_all](../Operators/image/view_all.md) | View the entire image |
| [bpy.ops.image.view_center_cursor](../Operators/image/view_center_cursor.md) | Center the view so that the cursor is in the middle of the view |
| [bpy.ops.image.view_cursor_center](../Operators/image/view_cursor_center.md) | Set 2D Cursor To Center View location |
| [bpy.ops.image.view_ndof](../Operators/image/view_ndof.md) | Use a 3D mouse device to pan/zoom the view |
| [bpy.ops.image.view_pan](../Operators/image/view_pan.md) | Pan the view |
| [bpy.ops.image.view_selected](../Operators/image/view_selected.md) | View all selected UVs |
| [bpy.ops.image.view_zoom](../Operators/image/view_zoom.md) | Zoom in/out the image |
| [bpy.ops.image.view_zoom_border](../Operators/image/view_zoom_border.md) | Zoom in the view to the nearest item contained in the border |
| [bpy.ops.image.view_zoom_in](../Operators/image/view_zoom_in.md) | Zoom in the image (centered around 2D cursor) |
| [bpy.ops.image.view_zoom_out](../Operators/image/view_zoom_out.md) | Zoom out the image (centered around 2D cursor) |
| [bpy.ops.image.view_zoom_ratio](../Operators/image/view_zoom_ratio.md) | Set zoom ratio of the view |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.image.open_images` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
