---
title: "Blender operators — action"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# action operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.action.bake_keys](../Operators/action/bake_keys.md) | Add keyframes on every frame between the selected keyframes |
| [bpy.ops.action.clean](../Operators/action/clean.md) | Simplify F-Curves by removing closely spaced keyframes |
| [bpy.ops.action.clickselect](../Operators/action/clickselect.md) | Select keyframes by clicking on them |
| [bpy.ops.action.copy](../Operators/action/copy.md) | Copy selected keyframes to the internal clipboard |
| [bpy.ops.action.delete](../Operators/action/delete.md) | Remove all selected keyframes |
| [bpy.ops.action.duplicate](../Operators/action/duplicate.md) | Make a copy of all selected keyframes |
| [bpy.ops.action.duplicate_move](../Operators/action/duplicate_move.md) | Make a copy of all selected keyframes and move them |
| [bpy.ops.action.easing_type](../Operators/action/easing_type.md) | Set easing type for the F-Curve segments starting from the selected keyframes |
| [bpy.ops.action.extrapolation_type](../Operators/action/extrapolation_type.md) | Set extrapolation mode for selected F-Curves |
| [bpy.ops.action.frame_jump](../Operators/action/frame_jump.md) | Set the current frame to the average frame value of selected keyframes |
| [bpy.ops.action.handle_type](../Operators/action/handle_type.md) | Set type of handle for selected keyframes |
| [bpy.ops.action.interpolation_type](../Operators/action/interpolation_type.md) | Set interpolation mode for the F-Curve segments starting from the selected keyframes |
| [bpy.ops.action.keyframe_insert](../Operators/action/keyframe_insert.md) | Insert keyframes for the specified channels |
| [bpy.ops.action.keyframe_type](../Operators/action/keyframe_type.md) | Set type of keyframe for the selected keyframes |
| [bpy.ops.action.layer_next](../Operators/action/layer_next.md) | Switch to editing action in animation layer above the current action in the NLA Stack |
| [bpy.ops.action.layer_prev](../Operators/action/layer_prev.md) | Switch to editing action in animation layer below the current action in the NLA Stack |
| [bpy.ops.action.markers_make_local](../Operators/action/markers_make_local.md) | Move selected scene markers to the active Action as local 'pose' markers |
| [bpy.ops.action.mirror](../Operators/action/mirror.md) | Flip selected keyframes over the selected mirror line |
| [bpy.ops.action.paste](../Operators/action/paste.md) | Paste keyframes from the internal clipboard for the selected channels, starting on the current frame |
| [bpy.ops.action.previewrange_set](../Operators/action/previewrange_set.md) | Set Preview Range based on extents of selected Keyframes |
| [bpy.ops.action.push_down](../Operators/action/push_down.md) | Push action down on to the NLA stack as a new strip |
| [bpy.ops.action.select_all](../Operators/action/select_all.md) | Toggle selection of all keyframes |
| [bpy.ops.action.select_box](../Operators/action/select_box.md) | Select all keyframes within the specified region |
| [bpy.ops.action.select_circle](../Operators/action/select_circle.md) | Select keyframe points using circle selection |
| [bpy.ops.action.select_column](../Operators/action/select_column.md) | Select all keyframes on the specified frame(s) |
| [bpy.ops.action.select_lasso](../Operators/action/select_lasso.md) | Select keyframe points using lasso selection |
| [bpy.ops.action.select_leftright](../Operators/action/select_leftright.md) | Select keyframes to the left or the right of the current frame |
| [bpy.ops.action.select_less](../Operators/action/select_less.md) | Deselect keyframes on ends of selection islands |
| [bpy.ops.action.select_linked](../Operators/action/select_linked.md) | Select keyframes occurring in the same F-Curves as selected ones |
| [bpy.ops.action.select_more](../Operators/action/select_more.md) | Select keyframes beside already selected ones |
| [bpy.ops.action.snap](../Operators/action/snap.md) | Snap selected keyframes to the times specified |
| [bpy.ops.action.stash](../Operators/action/stash.md) | Store this action in the NLA stack as a non-contributing strip for later use |
| [bpy.ops.action.stash_and_create](../Operators/action/stash_and_create.md) | Store this action in the NLA stack as a non-contributing strip for later use, and create a new action |
| [bpy.ops.action.unlink](../Operators/action/unlink.md) | Unlink this action from the active action slot (and/or exit Tweak Mode) |
| [bpy.ops.action.view_all](../Operators/action/view_all.md) | Reset viewable area to show full keyframe range |
| [bpy.ops.action.view_frame](../Operators/action/view_frame.md) | Move the view to the current frame |
| [bpy.ops.action.view_selected](../Operators/action/view_selected.md) | Reset viewable area to show selected keyframes range |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.action.new` | Create new action | Sparse description below four words and no parameter description at least four words; namespace row only. |
