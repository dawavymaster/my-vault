---
title: "Blender operators — anim"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# anim operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.anim.change_frame](../Operators/anim/change_frame.md) | Interactively change the current frame number |
| [bpy.ops.anim.channel_select_keys](../Operators/anim/channel_select_keys.md) | Select all keyframes of channel under mouse |
| [bpy.ops.anim.channel_view_pick](../Operators/anim/channel_view_pick.md) | Reset viewable area to show the channel under the cursor |
| [bpy.ops.anim.channels_bake](../Operators/anim/channels_bake.md) | Create keyframes following the current shape of F-Curves of selected channels |
| [bpy.ops.anim.channels_clean_empty](../Operators/anim/channels_clean_empty.md) | Delete all empty animation data containers from visible data-blocks |
| [bpy.ops.anim.channels_click](../Operators/anim/channels_click.md) | Handle mouse clicks over animation channels |
| [bpy.ops.anim.channels_collapse](../Operators/anim/channels_collapse.md) | Collapse (close) all selected expandable animation channels |
| [bpy.ops.anim.channels_delete](../Operators/anim/channels_delete.md) | Delete all selected animation channels |
| [bpy.ops.anim.channels_editable_toggle](../Operators/anim/channels_editable_toggle.md) | Toggle editability of selected channels |
| [bpy.ops.anim.channels_expand](../Operators/anim/channels_expand.md) | Expand (open) all selected expandable animation channels |
| [bpy.ops.anim.channels_fcurves_enable](../Operators/anim/channels_fcurves_enable.md) | Clear 'disabled' tag from all F-Curves to get broken F-Curves working again |
| [bpy.ops.anim.channels_group](../Operators/anim/channels_group.md) | Add selected F-Curves to a new group |
| [bpy.ops.anim.channels_move](../Operators/anim/channels_move.md) | Rearrange selected animation channels |
| [bpy.ops.anim.channels_rename](../Operators/anim/channels_rename.md) | Rename animation channel under mouse |
| [bpy.ops.anim.channels_select_all](../Operators/anim/channels_select_all.md) | Toggle selection of all animation channels |
| [bpy.ops.anim.channels_select_box](../Operators/anim/channels_select_box.md) | Select all animation channels within the specified region |
| [bpy.ops.anim.channels_select_filter](../Operators/anim/channels_select_filter.md) | Start entering text which filters the set of channels shown to only include those with matching names |
| [bpy.ops.anim.channels_setting_disable](../Operators/anim/channels_setting_disable.md) | Disable specified setting on all selected animation channels |
| [bpy.ops.anim.channels_setting_enable](../Operators/anim/channels_setting_enable.md) | Enable specified setting on all selected animation channels |
| [bpy.ops.anim.channels_setting_toggle](../Operators/anim/channels_setting_toggle.md) | Toggle specified setting on all selected animation channels |
| [bpy.ops.anim.channels_ungroup](../Operators/anim/channels_ungroup.md) | Remove selected F-Curves from their current groups |
| [bpy.ops.anim.channels_view_selected](../Operators/anim/channels_view_selected.md) | Reset viewable area to show the selected channels |
| [bpy.ops.anim.clear_useless_actions](../Operators/anim/clear_useless_actions.md) | Mark actions with no F-Curves for deletion after save and reload of file preserving "action libraries" |
| [bpy.ops.anim.convert_legacy_action](../Operators/anim/convert_legacy_action.md) | Convert a legacy Action to a layered Action on the active object |
| [bpy.ops.anim.copy_driver_button](../Operators/anim/copy_driver_button.md) | Copy the driver for the highlighted button |
| [bpy.ops.anim.driver_button_add](../Operators/anim/driver_button_add.md) | Add driver for the property under the cursor |
| [bpy.ops.anim.driver_button_edit](../Operators/anim/driver_button_edit.md) | Edit the drivers for the connected property represented by the highlighted button |
| [bpy.ops.anim.driver_button_remove](../Operators/anim/driver_button_remove.md) | Remove the driver(s) for the connected property(s) represented by the highlighted button |
| [bpy.ops.anim.end_frame_set](../Operators/anim/end_frame_set.md) | Set the current frame as the preview or scene end frame |
| [bpy.ops.anim.keyframe_clear_button](../Operators/anim/keyframe_clear_button.md) | Clear all keyframes on the currently active property |
| [bpy.ops.anim.keyframe_clear_v3d](../Operators/anim/keyframe_clear_v3d.md) | Remove all keyframe animation for selected objects |
| [bpy.ops.anim.keyframe_delete](../Operators/anim/keyframe_delete.md) | Delete keyframes on the current frame for all properties in the specified Keying Set |
| [bpy.ops.anim.keyframe_delete_button](../Operators/anim/keyframe_delete_button.md) | Delete current keyframe of current UI-active property |
| [bpy.ops.anim.keyframe_delete_by_name](../Operators/anim/keyframe_delete_by_name.md) | Alternate access to 'Delete Keyframe' for keymaps to use |
| [bpy.ops.anim.keyframe_delete_v3d](../Operators/anim/keyframe_delete_v3d.md) | Remove keyframes on current frame for selected objects and bones |
| [bpy.ops.anim.keyframe_insert](../Operators/anim/keyframe_insert.md) | Insert keyframes on the current frame using either the active keying set, or the user preferences if no keying set is active |
| [bpy.ops.anim.keyframe_insert_button](../Operators/anim/keyframe_insert_button.md) | Insert a keyframe for current UI-active property |
| [bpy.ops.anim.keyframe_insert_by_name](../Operators/anim/keyframe_insert_by_name.md) | Alternate access to 'Insert Keyframe' for keymaps to use |
| [bpy.ops.anim.keyframe_insert_menu](../Operators/anim/keyframe_insert_menu.md) | Insert Keyframes for specified Keying Set, with menu of available Keying Sets if undefined |
| [bpy.ops.anim.keying_set_active_set](../Operators/anim/keying_set_active_set.md) | Set a new active keying set |
| [bpy.ops.anim.keying_set_add](../Operators/anim/keying_set_add.md) | Add a new (empty) keying set to the active Scene |
| [bpy.ops.anim.keying_set_export](../Operators/anim/keying_set_export.md) | Export Keying Set to a Python script |
| [bpy.ops.anim.keying_set_path_add](../Operators/anim/keying_set_path_add.md) | Add empty path to active keying set |
| [bpy.ops.anim.keying_set_path_remove](../Operators/anim/keying_set_path_remove.md) | Remove active Path from active keying set |
| [bpy.ops.anim.keying_set_remove](../Operators/anim/keying_set_remove.md) | Remove the active keying set |
| [bpy.ops.anim.keyingset_button_add](../Operators/anim/keyingset_button_add.md) | Add current UI-active property to current keying set |
| [bpy.ops.anim.keyingset_button_remove](../Operators/anim/keyingset_button_remove.md) | Remove current UI-active property from current keying set |
| [bpy.ops.anim.merge_animation](../Operators/anim/merge_animation.md) | Merge the animation of the selected objects into the action of the active object. Actions are not deleted by this, but might end up with zero users |
| [bpy.ops.anim.paste_driver_button](../Operators/anim/paste_driver_button.md) | Paste the driver in the internal clipboard to the highlighted button |
| [bpy.ops.anim.previewrange_set](../Operators/anim/previewrange_set.md) | Interactively define frame range used for playback |
| [bpy.ops.anim.scene_range_frame](../Operators/anim/scene_range_frame.md) | Reset the horizontal view to the current scene frame range, taking the preview range into account if it is active |
| [bpy.ops.anim.separate_slots](../Operators/anim/separate_slots.md) | Move all slots of the action on the active object into newly created, separate actions. All users of those slots will be reassigned to the new actions. The current action won't be deleted but will be empty and might end up having zero users |
| [bpy.ops.anim.slot_channels_move_to_new_action](../Operators/anim/slot_channels_move_to_new_action.md) | Move the selected slots into a newly created action |
| [bpy.ops.anim.slot_new_for_id](../Operators/anim/slot_new_for_id.md) | Create a new action slot for this data-block, to hold its animation |
| [bpy.ops.anim.slot_unassign_from_constraint](../Operators/anim/slot_unassign_from_constraint.md) | Un-assign the action slot from this constraint |
| [bpy.ops.anim.slot_unassign_from_id](../Operators/anim/slot_unassign_from_id.md) | Un-assign the action slot, effectively making this data-block non-animated |
| [bpy.ops.anim.slot_unassign_from_nla_strip](../Operators/anim/slot_unassign_from_nla_strip.md) | Un-assign the action slot from this NLA strip, effectively making it non-animated |
| [bpy.ops.anim.start_frame_set](../Operators/anim/start_frame_set.md) | Set the current frame as the preview or scene start frame |
| [bpy.ops.anim.update_animated_transform_constraints](../Operators/anim/update_animated_transform_constraints.md) | Update f-curves/drivers affecting Transform constraints (use it with files from 2.70 and earlier) |
| [bpy.ops.anim.view_curve_in_graph_editor](../Operators/anim/view_curve_in_graph_editor.md) | Frame the property under the cursor in the Graph Editor |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.anim.previewrange_clear` | Clear preview range | Sparse description below four words and no parameter description at least four words; namespace row only. |
