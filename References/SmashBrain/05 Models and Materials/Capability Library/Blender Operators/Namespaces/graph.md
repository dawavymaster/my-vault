---
title: "Blender operators — graph"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# graph operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.graph.bake_keys](../Operators/graph/bake_keys.md) | Add keyframes on every frame between the selected keyframes |
| [bpy.ops.graph.blend_offset](../Operators/graph/blend_offset.md) | Shift selected keys to the value of the neighboring keys as a block |
| [bpy.ops.graph.blend_to_default](../Operators/graph/blend_to_default.md) | Blend selected keys to their default value from their current position |
| [bpy.ops.graph.blend_to_ease](../Operators/graph/blend_to_ease.md) | Blends keyframes from current state to an ease-in or ease-out curve |
| [bpy.ops.graph.blend_to_neighbor](../Operators/graph/blend_to_neighbor.md) | Blend selected keyframes to their left or right neighbor |
| [bpy.ops.graph.breakdown](../Operators/graph/breakdown.md) | Move selected keyframes to an inbetween position relative to adjacent keys |
| [bpy.ops.graph.butterworth_smooth](../Operators/graph/butterworth_smooth.md) | Smooth an F-Curve while maintaining the general shape of the curve |
| [bpy.ops.graph.clean](../Operators/graph/clean.md) | Simplify F-Curves by removing closely spaced keyframes |
| [bpy.ops.graph.click_insert](../Operators/graph/click_insert.md) | Insert new keyframe at the cursor position for the active F-Curve |
| [bpy.ops.graph.clickselect](../Operators/graph/clickselect.md) | Select keyframes by clicking on them |
| [bpy.ops.graph.copy](../Operators/graph/copy.md) | Copy selected keyframes to the internal clipboard |
| [bpy.ops.graph.cursor_set](../Operators/graph/cursor_set.md) | Interactively set the current frame and value cursor |
| [bpy.ops.graph.decimate](../Operators/graph/decimate.md) | Decimate F-Curves by removing keyframes that influence the curve shape the least |
| [bpy.ops.graph.delete](../Operators/graph/delete.md) | Remove all selected keyframes |
| [bpy.ops.graph.driver_delete_invalid](../Operators/graph/driver_delete_invalid.md) | Delete all visible drivers considered invalid |
| [bpy.ops.graph.driver_variables_copy](../Operators/graph/driver_variables_copy.md) | Copy the driver variables of the active driver |
| [bpy.ops.graph.driver_variables_paste](../Operators/graph/driver_variables_paste.md) | Add copied driver variables to the active driver |
| [bpy.ops.graph.duplicate](../Operators/graph/duplicate.md) | Make a copy of all selected keyframes |
| [bpy.ops.graph.duplicate_move](../Operators/graph/duplicate_move.md) | Make a copy of all selected keyframes and move them |
| [bpy.ops.graph.ease](../Operators/graph/ease.md) | Align keyframes on a ease-in or ease-out curve |
| [bpy.ops.graph.easing_type](../Operators/graph/easing_type.md) | Set easing type for the F-Curve segments starting from the selected keyframes |
| [bpy.ops.graph.equalize_handles](../Operators/graph/equalize_handles.md) | Ensure selected keyframes' handles have equal length, optionally making them horizontal. Automatic, Automatic Clamped, or Vector handle types will be converted to Aligned |
| [bpy.ops.graph.euler_filter](../Operators/graph/euler_filter.md) | Fix large jumps and flips in the selected Euler Rotation F-Curves arising from rotation values being clipped when baking physics |
| [bpy.ops.graph.extrapolation_type](../Operators/graph/extrapolation_type.md) | Set extrapolation mode for selected F-Curves |
| [bpy.ops.graph.fmodifier_add](../Operators/graph/fmodifier_add.md) | Add F-Modifier to the active/selected F-Curves |
| [bpy.ops.graph.fmodifier_copy](../Operators/graph/fmodifier_copy.md) | Copy the F-Modifier(s) of the active F-Curve |
| [bpy.ops.graph.fmodifier_paste](../Operators/graph/fmodifier_paste.md) | Add copied F-Modifiers to the selected F-Curves |
| [bpy.ops.graph.frame_jump](../Operators/graph/frame_jump.md) | Place the cursor on the midpoint of selected keyframes |
| [bpy.ops.graph.gaussian_smooth](../Operators/graph/gaussian_smooth.md) | Smooth the curve using a Gaussian filter |
| [bpy.ops.graph.ghost_curves_clear](../Operators/graph/ghost_curves_clear.md) | Clear F-Curve snapshots (Ghosts) for active Graph Editor |
| [bpy.ops.graph.ghost_curves_create](../Operators/graph/ghost_curves_create.md) | Create snapshot (Ghosts) of selected F-Curves as background aid for active Graph Editor |
| [bpy.ops.graph.handle_type](../Operators/graph/handle_type.md) | Set type of handle for selected keyframes |
| [bpy.ops.graph.hide](../Operators/graph/hide.md) | Hide selected curves from Graph Editor view |
| [bpy.ops.graph.interpolation_type](../Operators/graph/interpolation_type.md) | Set interpolation mode for the F-Curve segments starting from the selected keyframes |
| [bpy.ops.graph.keyframe_insert](../Operators/graph/keyframe_insert.md) | Insert keyframes for the specified channels |
| [bpy.ops.graph.keyframe_jump](../Operators/graph/keyframe_jump.md) | Jump to previous/next keyframe |
| [bpy.ops.graph.keys_to_samples](../Operators/graph/keys_to_samples.md) | Convert selected channels to an uneditable set of samples to save storage space |
| [bpy.ops.graph.match_slope](../Operators/graph/match_slope.md) | Blend selected keys to the slope of neighboring ones |
| [bpy.ops.graph.mirror](../Operators/graph/mirror.md) | Flip selected keyframes over the selected mirror line |
| [bpy.ops.graph.paste](../Operators/graph/paste.md) | Paste keyframes from the internal clipboard for the selected channels, starting on the current frame |
| [bpy.ops.graph.previewrange_set](../Operators/graph/previewrange_set.md) | Set Preview Range based on range of selected keyframes |
| [bpy.ops.graph.push_pull](../Operators/graph/push_pull.md) | Exaggerate or minimize the value of the selected keys |
| [bpy.ops.graph.reveal](../Operators/graph/reveal.md) | Make previously hidden curves visible again in Graph Editor view |
| [bpy.ops.graph.samples_to_keys](../Operators/graph/samples_to_keys.md) | Convert selected channels from samples to keyframes |
| [bpy.ops.graph.scale_average](../Operators/graph/scale_average.md) | Scale selected key values by their combined average |
| [bpy.ops.graph.scale_from_neighbor](../Operators/graph/scale_from_neighbor.md) | Increase or decrease the value of selected keys in relationship to the neighboring one |
| [bpy.ops.graph.select_all](../Operators/graph/select_all.md) | Toggle selection of all keyframes |
| [bpy.ops.graph.select_box](../Operators/graph/select_box.md) | Select all keyframes within the specified region |
| [bpy.ops.graph.select_circle](../Operators/graph/select_circle.md) | Select keyframe points using circle selection |
| [bpy.ops.graph.select_column](../Operators/graph/select_column.md) | Select all keyframes on the specified frame(s) |
| [bpy.ops.graph.select_key_handles](../Operators/graph/select_key_handles.md) | For selected keyframes, select/deselect any combination of the key itself and its handles |
| [bpy.ops.graph.select_lasso](../Operators/graph/select_lasso.md) | Select keyframe points using lasso selection |
| [bpy.ops.graph.select_leftright](../Operators/graph/select_leftright.md) | Select keyframes to the left or the right of the current frame |
| [bpy.ops.graph.select_less](../Operators/graph/select_less.md) | Deselect keyframes on ends of selection islands |
| [bpy.ops.graph.select_linked](../Operators/graph/select_linked.md) | Select keyframes occurring in the same F-Curves as selected ones |
| [bpy.ops.graph.select_more](../Operators/graph/select_more.md) | Select keyframes beside already selected ones |
| [bpy.ops.graph.shear](../Operators/graph/shear.md) | Affect the value of the keys linearly, keeping the same relationship between them using either the left or the right key as reference |
| [bpy.ops.graph.smooth](../Operators/graph/smooth.md) | Apply weighted moving means to make selected F-Curves less bumpy |
| [bpy.ops.graph.snap](../Operators/graph/snap.md) | Snap selected keyframes to the chosen times/values |
| [bpy.ops.graph.snap_cursor_value](../Operators/graph/snap_cursor_value.md) | Place the cursor value on the average value of selected keyframes |
| [bpy.ops.graph.sound_to_samples](../Operators/graph/sound_to_samples.md) | Bakes a sound wave to samples on selected channels |
| [bpy.ops.graph.time_offset](../Operators/graph/time_offset.md) | Shifts the value of selected keys in time |
| [bpy.ops.graph.view_all](../Operators/graph/view_all.md) | Reset viewable area to show full keyframe range |
| [bpy.ops.graph.view_frame](../Operators/graph/view_frame.md) | Move the view to the current frame |
| [bpy.ops.graph.view_selected](../Operators/graph/view_selected.md) | Reset viewable area to show selected keyframe range |
