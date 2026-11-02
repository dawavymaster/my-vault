---
title: "Blender operators — paint"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# paint operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.paint.add_simple_uvs](../Operators/paint/add_simple_uvs.md) | Add cube map UVs on mesh |
| [bpy.ops.paint.add_texture_paint_slot](../Operators/paint/add_texture_paint_slot.md) | Add a paint slot |
| [bpy.ops.paint.brush_colors_flip](../Operators/paint/brush_colors_flip.md) | Swap primary and secondary brush colors |
| [bpy.ops.paint.face_select_all](../Operators/paint/face_select_all.md) | Change selection for all faces |
| [bpy.ops.paint.face_select_hide](../Operators/paint/face_select_hide.md) | Hide selected faces |
| [bpy.ops.paint.face_select_less](../Operators/paint/face_select_less.md) | Deselect Faces connected to existing selection |
| [bpy.ops.paint.face_select_linked_pick](../Operators/paint/face_select_linked_pick.md) | Select linked faces under the cursor |
| [bpy.ops.paint.face_select_loop](../Operators/paint/face_select_loop.md) | Select face loop under the cursor |
| [bpy.ops.paint.face_select_more](../Operators/paint/face_select_more.md) | Select Faces connected to existing selection |
| [bpy.ops.paint.face_vert_reveal](../Operators/paint/face_vert_reveal.md) | Reveal hidden faces and vertices |
| [bpy.ops.paint.grab_clone](../Operators/paint/grab_clone.md) | Move the clone source image |
| [bpy.ops.paint.hide_show](../Operators/paint/hide_show.md) | Hide/show some vertices |
| [bpy.ops.paint.hide_show_all](../Operators/paint/hide_show_all.md) | Hide/show all vertices |
| [bpy.ops.paint.hide_show_lasso_gesture](../Operators/paint/hide_show_lasso_gesture.md) | Hide/show some vertices |
| [bpy.ops.paint.hide_show_line_gesture](../Operators/paint/hide_show_line_gesture.md) | Hide/show some vertices |
| [bpy.ops.paint.hide_show_masked](../Operators/paint/hide_show_masked.md) | Hide/show all masked vertices above a threshold |
| [bpy.ops.paint.hide_show_polyline_gesture](../Operators/paint/hide_show_polyline_gesture.md) | Hide/show some vertices |
| [bpy.ops.paint.image_from_view](../Operators/paint/image_from_view.md) | Make an image from biggest 3D view for reprojection |
| [bpy.ops.paint.image_paint](../Operators/paint/image_paint.md) | Paint a stroke into the image |
| [bpy.ops.paint.mask_box_gesture](../Operators/paint/mask_box_gesture.md) | Mask within a rectangle defined by the cursor |
| [bpy.ops.paint.mask_flood_fill](../Operators/paint/mask_flood_fill.md) | Fill the whole mask with a given value, or invert its values |
| [bpy.ops.paint.mask_lasso_gesture](../Operators/paint/mask_lasso_gesture.md) | Mask within a shape defined by the cursor |
| [bpy.ops.paint.mask_line_gesture](../Operators/paint/mask_line_gesture.md) | Mask to one side of a line defined by the cursor |
| [bpy.ops.paint.mask_polyline_gesture](../Operators/paint/mask_polyline_gesture.md) | Mask within a shape defined by the cursor |
| [bpy.ops.paint.project_image](../Operators/paint/project_image.md) | Project an edited render from the active camera back onto the object |
| [bpy.ops.paint.sample_color](../Operators/paint/sample_color.md) | Use the mouse to sample a color in the image |
| [bpy.ops.paint.texture_paint_toggle](../Operators/paint/texture_paint_toggle.md) | Toggle texture paint mode in 3D view |
| [bpy.ops.paint.vert_select_all](../Operators/paint/vert_select_all.md) | Change selection for all vertices |
| [bpy.ops.paint.vert_select_hide](../Operators/paint/vert_select_hide.md) | Hide selected vertices |
| [bpy.ops.paint.vert_select_less](../Operators/paint/vert_select_less.md) | Deselect Vertices connected to existing selection |
| [bpy.ops.paint.vert_select_linked_pick](../Operators/paint/vert_select_linked_pick.md) | Select linked vertices under the cursor |
| [bpy.ops.paint.vert_select_more](../Operators/paint/vert_select_more.md) | Select Vertices connected to existing selection |
| [bpy.ops.paint.vert_select_ungrouped](../Operators/paint/vert_select_ungrouped.md) | Select vertices without a group |
| [bpy.ops.paint.vertex_color_brightness_contrast](../Operators/paint/vertex_color_brightness_contrast.md) | Adjust vertex color brightness/contrast |
| [bpy.ops.paint.vertex_color_dirt](../Operators/paint/vertex_color_dirt.md) | Generate a dirt map gradient based on cavity |
| [bpy.ops.paint.vertex_color_from_weight](../Operators/paint/vertex_color_from_weight.md) | Convert active weight into gray scale vertex colors |
| [bpy.ops.paint.vertex_color_hsv](../Operators/paint/vertex_color_hsv.md) | Adjust vertex color Hue/Saturation/Value |
| [bpy.ops.paint.vertex_color_levels](../Operators/paint/vertex_color_levels.md) | Adjust levels of vertex colors |
| [bpy.ops.paint.vertex_color_set](../Operators/paint/vertex_color_set.md) | Fill the active vertex color layer with the current paint color |
| [bpy.ops.paint.vertex_color_smooth](../Operators/paint/vertex_color_smooth.md) | Smooth colors across vertices |
| [bpy.ops.paint.vertex_paint](../Operators/paint/vertex_paint.md) | Paint a stroke in the active color attribute layer |
| [bpy.ops.paint.vertex_paint_toggle](../Operators/paint/vertex_paint_toggle.md) | Toggle the vertex paint mode in 3D view |
| [bpy.ops.paint.visibility_filter](../Operators/paint/visibility_filter.md) | Edit the visibility of the current mesh |
| [bpy.ops.paint.visibility_invert](../Operators/paint/visibility_invert.md) | Invert the visibility of all vertices |
| [bpy.ops.paint.weight_from_bones](../Operators/paint/weight_from_bones.md) | Set the weights of the groups matching the attached armature's selected bones, using the distance between the vertices and the bones |
| [bpy.ops.paint.weight_gradient](../Operators/paint/weight_gradient.md) | Draw a line to apply a weight gradient to selected vertices |
| [bpy.ops.paint.weight_paint](../Operators/paint/weight_paint.md) | Paint a stroke in the current vertex group's weights |
| [bpy.ops.paint.weight_paint_toggle](../Operators/paint/weight_paint_toggle.md) | Toggle weight paint mode in 3D view |
| [bpy.ops.paint.weight_sample](../Operators/paint/weight_sample.md) | Use the mouse to sample a weight in the 3D view |
| [bpy.ops.paint.weight_sample_group](../Operators/paint/weight_sample_group.md) | Select one of the vertex groups available under current mouse position |
| [bpy.ops.paint.weight_set](../Operators/paint/weight_set.md) | Fill the active vertex group with the current paint weight |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.paint.face_select_linked` | Select linked faces | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.paint.vert_select_linked` | Select linked vertices | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.paint.vertex_color_invert` | Invert RGB values | Sparse description below four words and no parameter description at least four words; namespace row only. |
