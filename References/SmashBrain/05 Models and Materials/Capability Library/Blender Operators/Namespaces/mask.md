---
title: "Blender operators — mask"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# mask operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.mask.add_feather_vertex](../Operators/mask/add_feather_vertex.md) | Add vertex to feather |
| [bpy.ops.mask.add_feather_vertex_slide](../Operators/mask/add_feather_vertex_slide.md) | Add new vertex to feather and slide it |
| [bpy.ops.mask.add_vertex](../Operators/mask/add_vertex.md) | Add vertex to active spline |
| [bpy.ops.mask.add_vertex_slide](../Operators/mask/add_vertex_slide.md) | Add new vertex and slide it |
| [bpy.ops.mask.copy_splines](../Operators/mask/copy_splines.md) | Copy the selected splines to the internal clipboard |
| [bpy.ops.mask.cyclic_toggle](../Operators/mask/cyclic_toggle.md) | Toggle cyclic for selected splines |
| [bpy.ops.mask.delete](../Operators/mask/delete.md) | Delete selected control points or splines |
| [bpy.ops.mask.duplicate](../Operators/mask/duplicate.md) | Duplicate selected control points and segments between them |
| [bpy.ops.mask.duplicate_move](../Operators/mask/duplicate_move.md) | Duplicate mask and move |
| [bpy.ops.mask.feather_weight_clear](../Operators/mask/feather_weight_clear.md) | Reset the feather weight to zero |
| [bpy.ops.mask.handle_type_set](../Operators/mask/handle_type_set.md) | Set type of handles for selected control points |
| [bpy.ops.mask.hide_view_clear](../Operators/mask/hide_view_clear.md) | Reveal temporarily hidden mask layers |
| [bpy.ops.mask.hide_view_set](../Operators/mask/hide_view_set.md) | Temporarily hide mask layers |
| [bpy.ops.mask.layer_move](../Operators/mask/layer_move.md) | Move the active layer up/down in the list |
| [bpy.ops.mask.layer_new](../Operators/mask/layer_new.md) | Add new mask layer for masking |
| [bpy.ops.mask.new](../Operators/mask/new.md) | Create new mask |
| [bpy.ops.mask.normals_make_consistent](../Operators/mask/normals_make_consistent.md) | Recalculate the direction of selected handles |
| [bpy.ops.mask.parent_clear](../Operators/mask/parent_clear.md) | Clear the mask's parenting |
| [bpy.ops.mask.parent_set](../Operators/mask/parent_set.md) | Set the mask's parenting |
| [bpy.ops.mask.paste_splines](../Operators/mask/paste_splines.md) | Paste splines from the internal clipboard |
| [bpy.ops.mask.primitive_circle_add](../Operators/mask/primitive_circle_add.md) | Add new circle-shaped spline |
| [bpy.ops.mask.primitive_square_add](../Operators/mask/primitive_square_add.md) | Add new square-shaped spline |
| [bpy.ops.mask.select](../Operators/mask/select.md) | Select spline points |
| [bpy.ops.mask.select_all](../Operators/mask/select_all.md) | Change selection of all curve points |
| [bpy.ops.mask.select_box](../Operators/mask/select_box.md) | Select curve points using box selection |
| [bpy.ops.mask.select_circle](../Operators/mask/select_circle.md) | Select curve points using circle selection |
| [bpy.ops.mask.select_lasso](../Operators/mask/select_lasso.md) | Select curve points using lasso selection |
| [bpy.ops.mask.select_less](../Operators/mask/select_less.md) | Deselect spline points at the boundary of each selection region |
| [bpy.ops.mask.select_linked](../Operators/mask/select_linked.md) | Select all curve points linked to already selected ones |
| [bpy.ops.mask.select_linked_pick](../Operators/mask/select_linked_pick.md) | (De)select all points linked to the curve under the mouse cursor |
| [bpy.ops.mask.select_more](../Operators/mask/select_more.md) | Select more spline points connected to initial selection |
| [bpy.ops.mask.shape_key_clear](../Operators/mask/shape_key_clear.md) | Remove mask shape keyframe for active mask layer at the current frame |
| [bpy.ops.mask.shape_key_feather_reset](../Operators/mask/shape_key_feather_reset.md) | Reset feather weights on all selected points animation values |
| [bpy.ops.mask.shape_key_insert](../Operators/mask/shape_key_insert.md) | Insert mask shape keyframe for active mask layer at the current frame |
| [bpy.ops.mask.shape_key_rekey](../Operators/mask/shape_key_rekey.md) | Recalculate animation data on selected points for frames selected in the dopesheet |
| [bpy.ops.mask.slide_point](../Operators/mask/slide_point.md) | Slide control points |
| [bpy.ops.mask.slide_spline_curvature](../Operators/mask/slide_spline_curvature.md) | Slide a point on the spline to define its curvature |
| [bpy.ops.mask.switch_direction](../Operators/mask/switch_direction.md) | Switch direction of selected splines |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.mask.layer_remove` | Remove mask layer | Sparse description below four words and no parameter description at least four words; namespace row only. |
