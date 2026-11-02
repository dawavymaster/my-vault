---
title: "Blender operators — nla"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# nla operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.nla.action_pushdown](../Operators/nla/action_pushdown.md) | Push action down onto the top of the NLA stack as a new strip |
| [bpy.ops.nla.action_sync_length](../Operators/nla/action_sync_length.md) | Synchronize the length of the referenced Action with the length used in the strip |
| [bpy.ops.nla.action_unlink](../Operators/nla/action_unlink.md) | Unlink this action from the active action slot (and/or exit Tweak Mode) |
| [bpy.ops.nla.actionclip_add](../Operators/nla/actionclip_add.md) | Add an Action-Clip strip (i.e. an NLA Strip referencing an Action) to the active track |
| [bpy.ops.nla.apply_scale](../Operators/nla/apply_scale.md) | Apply scaling of selected strips to their referenced Actions |
| [bpy.ops.nla.bake](../Operators/nla/bake.md) | Bake all selected objects location/scale/rotation animation to an action |
| [bpy.ops.nla.channels_click](../Operators/nla/channels_click.md) | Handle clicks to select NLA tracks |
| [bpy.ops.nla.clear_scale](../Operators/nla/clear_scale.md) | Reset scaling of selected strips |
| [bpy.ops.nla.click_select](../Operators/nla/click_select.md) | Handle clicks to select NLA Strips |
| [bpy.ops.nla.duplicate](../Operators/nla/duplicate.md) | Duplicate selected NLA-Strips, adding the new strips to new track(s) |
| [bpy.ops.nla.duplicate_linked_move](../Operators/nla/duplicate_linked_move.md) | Duplicate Linked selected NLA-Strips, adding the new strips to new track(s) |
| [bpy.ops.nla.duplicate_move](../Operators/nla/duplicate_move.md) | Duplicate selected NLA-Strips, adding the new strips to new track(s) |
| [bpy.ops.nla.fmodifier_add](../Operators/nla/fmodifier_add.md) | Add F-Modifier to the active/selected NLA-Strips |
| [bpy.ops.nla.fmodifier_copy](../Operators/nla/fmodifier_copy.md) | Copy the F-Modifier(s) of the active NLA-Strip |
| [bpy.ops.nla.fmodifier_paste](../Operators/nla/fmodifier_paste.md) | Add copied F-Modifiers to the selected NLA-Strips |
| [bpy.ops.nla.make_single_user](../Operators/nla/make_single_user.md) | Make linked action local to each strip |
| [bpy.ops.nla.meta_add](../Operators/nla/meta_add.md) | Add new meta-strips incorporating the selected strips |
| [bpy.ops.nla.meta_remove](../Operators/nla/meta_remove.md) | Separate out the strips held by the selected meta-strips |
| [bpy.ops.nla.move_down](../Operators/nla/move_down.md) | Move selected strips down a track if there's room |
| [bpy.ops.nla.move_up](../Operators/nla/move_up.md) | Move selected strips up a track if there's room |
| [bpy.ops.nla.mute_toggle](../Operators/nla/mute_toggle.md) | Mute or un-mute selected strips |
| [bpy.ops.nla.previewrange_set](../Operators/nla/previewrange_set.md) | Set Preview Range based on extends of selected strips |
| [bpy.ops.nla.select_all](../Operators/nla/select_all.md) | Select or deselect all NLA-Strips |
| [bpy.ops.nla.select_box](../Operators/nla/select_box.md) | Use box selection to grab NLA-Strips |
| [bpy.ops.nla.select_leftright](../Operators/nla/select_leftright.md) | Select strips to the left or the right of the current frame |
| [bpy.ops.nla.selected_objects_add](../Operators/nla/selected_objects_add.md) | Make selected objects appear in NLA Editor by adding Animation Data |
| [bpy.ops.nla.snap](../Operators/nla/snap.md) | Move start of strips to specified time |
| [bpy.ops.nla.soundclip_add](../Operators/nla/soundclip_add.md) | Add a strip for controlling when speaker plays its sound clip |
| [bpy.ops.nla.split](../Operators/nla/split.md) | Split selected strips at their midpoints |
| [bpy.ops.nla.swap](../Operators/nla/swap.md) | Swap order of selected strips within tracks |
| [bpy.ops.nla.tracks_add](../Operators/nla/tracks_add.md) | Add NLA-Tracks above/after the selected tracks |
| [bpy.ops.nla.tracks_delete](../Operators/nla/tracks_delete.md) | Delete selected NLA-Tracks and the strips they contain |
| [bpy.ops.nla.transition_add](../Operators/nla/transition_add.md) | Add a transition strip between two adjacent selected strips |
| [bpy.ops.nla.tweakmode_enter](../Operators/nla/tweakmode_enter.md) | Enter tweaking mode for the action referenced by the active strip to edit its keyframes |
| [bpy.ops.nla.tweakmode_exit](../Operators/nla/tweakmode_exit.md) | Exit tweaking mode for the action referenced by the active strip |
| [bpy.ops.nla.view_all](../Operators/nla/view_all.md) | Reset viewable area to show full strips range |
| [bpy.ops.nla.view_frame](../Operators/nla/view_frame.md) | Move the view to the current frame |
| [bpy.ops.nla.view_selected](../Operators/nla/view_selected.md) | Reset viewable area to show selected strips range |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.nla.delete` | Delete selected strips | Sparse description below four words and no parameter description at least four words; namespace row only. |
