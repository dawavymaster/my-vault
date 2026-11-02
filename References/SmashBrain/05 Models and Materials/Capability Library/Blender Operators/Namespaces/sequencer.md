---
title: "Blender operators — sequencer"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# sequencer operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.sequencer.change_scene](../Operators/sequencer/change_scene.md) | Change Scene assigned to Strip |
| [bpy.ops.sequencer.connect](../Operators/sequencer/connect.md) | Link selected strips together for simplified group selection |
| [bpy.ops.sequencer.copy](../Operators/sequencer/copy.md) | Copy the selected strips to the internal clipboard |
| [bpy.ops.sequencer.crossfade_sounds](../Operators/sequencer/crossfade_sounds.md) | Do cross-fading volume animation of two selected sound strips |
| [bpy.ops.sequencer.cursor_set](../Operators/sequencer/cursor_set.md) | Set 2D cursor location |
| [bpy.ops.sequencer.deinterlace_selected_movies](../Operators/sequencer/deinterlace_selected_movies.md) | Deinterlace all selected movie sources |
| [bpy.ops.sequencer.delete](../Operators/sequencer/delete.md) | Delete selected strips from the sequencer |
| [bpy.ops.sequencer.disconnect](../Operators/sequencer/disconnect.md) | Unlink selected strips so that they can be selected individually |
| [bpy.ops.sequencer.duplicate](../Operators/sequencer/duplicate.md) | Duplicate the selected strips |
| [bpy.ops.sequencer.duplicate_move](../Operators/sequencer/duplicate_move.md) | Duplicate selected strips and move them |
| [bpy.ops.sequencer.effect_strip_add](../Operators/sequencer/effect_strip_add.md) | Add an effect to the sequencer, most are applied on top of existing strips |
| [bpy.ops.sequencer.enable_proxies](../Operators/sequencer/enable_proxies.md) | Enable selected proxies on all selected Movie and Image strips |
| [bpy.ops.sequencer.export_subtitles](../Operators/sequencer/export_subtitles.md) | Export .srt file containing text strips |
| [bpy.ops.sequencer.fades_add](../Operators/sequencer/fades_add.md) | Adds or updates a fade animation for either visual or audio strips |
| [bpy.ops.sequencer.fades_clear](../Operators/sequencer/fades_clear.md) | Removes fade animation from selected sequences |
| [bpy.ops.sequencer.gap_insert](../Operators/sequencer/gap_insert.md) | Insert gap at current frame to first strips at the right, independent of selection or locked state of strips |
| [bpy.ops.sequencer.gap_remove](../Operators/sequencer/gap_remove.md) | Remove gap at current frame to first strip at the right, independent of selection or locked state of strips |
| [bpy.ops.sequencer.image_strip_add](../Operators/sequencer/image_strip_add.md) | Add an image or image sequence to the sequencer |
| [bpy.ops.sequencer.images_separate](../Operators/sequencer/images_separate.md) | On image sequence strips, it returns a strip for each image |
| [bpy.ops.sequencer.lock](../Operators/sequencer/lock.md) | Lock strips so they can't be transformed |
| [bpy.ops.sequencer.mask_strip_add](../Operators/sequencer/mask_strip_add.md) | Add a mask strip to the sequencer |
| [bpy.ops.sequencer.meta_make](../Operators/sequencer/meta_make.md) | Group selected strips into a meta-strip |
| [bpy.ops.sequencer.meta_separate](../Operators/sequencer/meta_separate.md) | Put the contents of a meta-strip back in the sequencer |
| [bpy.ops.sequencer.meta_toggle](../Operators/sequencer/meta_toggle.md) | Toggle a meta-strip (to edit enclosed strips) |
| [bpy.ops.sequencer.movie_strip_add](../Operators/sequencer/movie_strip_add.md) | Add a movie strip to the sequencer |
| [bpy.ops.sequencer.movieclip_strip_add](../Operators/sequencer/movieclip_strip_add.md) | Add a movieclip strip to the sequencer |
| [bpy.ops.sequencer.mute](../Operators/sequencer/mute.md) | Mute (un)selected strips |
| [bpy.ops.sequencer.offset_clear](../Operators/sequencer/offset_clear.md) | Clear strip offsets from the start and end frames |
| [bpy.ops.sequencer.paste](../Operators/sequencer/paste.md) | Paste strips from the internal clipboard |
| [bpy.ops.sequencer.preview_duplicate_move](../Operators/sequencer/preview_duplicate_move.md) | Duplicate selected strips and move them |
| [bpy.ops.sequencer.reassign_inputs](../Operators/sequencer/reassign_inputs.md) | Reassign the inputs for the effect strip |
| [bpy.ops.sequencer.rebuild_proxy](../Operators/sequencer/rebuild_proxy.md) | Rebuild all selected proxies and timecode indices |
| [bpy.ops.sequencer.refresh_all](../Operators/sequencer/refresh_all.md) | Refresh the sequencer editor |
| [bpy.ops.sequencer.reload](../Operators/sequencer/reload.md) | Reload strips in the sequencer |
| [bpy.ops.sequencer.rendersize](../Operators/sequencer/rendersize.md) | Set render size and aspect from active sequence |
| [bpy.ops.sequencer.retiming_add_freeze_frame_slide](../Operators/sequencer/retiming_add_freeze_frame_slide.md) | Add freeze frame and move it |
| [bpy.ops.sequencer.retiming_add_transition_slide](../Operators/sequencer/retiming_add_transition_slide.md) | Add smooth transition between 2 retimed segments and change its duration |
| [bpy.ops.sequencer.retiming_freeze_frame_add](../Operators/sequencer/retiming_freeze_frame_add.md) | Add freeze frame |
| [bpy.ops.sequencer.retiming_key_add](../Operators/sequencer/retiming_key_add.md) | Add retiming Key |
| [bpy.ops.sequencer.retiming_key_delete](../Operators/sequencer/retiming_key_delete.md) | Delete selected strips from the sequencer |
| [bpy.ops.sequencer.retiming_segment_speed_set](../Operators/sequencer/retiming_segment_speed_set.md) | Set speed of retimed segment |
| [bpy.ops.sequencer.retiming_show](../Operators/sequencer/retiming_show.md) | Show retiming keys in selected strips |
| [bpy.ops.sequencer.retiming_transition_add](../Operators/sequencer/retiming_transition_add.md) | Add smooth transition between 2 retimed segments |
| [bpy.ops.sequencer.sample](../Operators/sequencer/sample.md) | Use mouse to sample color in current frame |
| [bpy.ops.sequencer.scene_frame_range_update](../Operators/sequencer/scene_frame_range_update.md) | Update frame range of scene strip |
| [bpy.ops.sequencer.scene_strip_add](../Operators/sequencer/scene_strip_add.md) | Add a strip to the sequencer using a Blender scene as a source |
| [bpy.ops.sequencer.scene_strip_add_new](../Operators/sequencer/scene_strip_add_new.md) | Create a new Strip and assign a new Scene as source |
| [bpy.ops.sequencer.select](../Operators/sequencer/select.md) | Select a strip (last selected becomes the "active strip") |
| [bpy.ops.sequencer.select_all](../Operators/sequencer/select_all.md) | Select or deselect all strips |
| [bpy.ops.sequencer.select_box](../Operators/sequencer/select_box.md) | Select strips using box selection |
| [bpy.ops.sequencer.select_grouped](../Operators/sequencer/select_grouped.md) | Select all strips grouped by various properties |
| [bpy.ops.sequencer.select_handle](../Operators/sequencer/select_handle.md) | Select strip handle |
| [bpy.ops.sequencer.select_handles](../Operators/sequencer/select_handles.md) | Select gizmo handles on the sides of the selected strip |
| [bpy.ops.sequencer.select_less](../Operators/sequencer/select_less.md) | Shrink the current selection of adjacent selected strips |
| [bpy.ops.sequencer.select_linked](../Operators/sequencer/select_linked.md) | Select all strips adjacent to the current selection |
| [bpy.ops.sequencer.select_linked_pick](../Operators/sequencer/select_linked_pick.md) | Select a chain of linked strips nearest to the mouse pointer |
| [bpy.ops.sequencer.select_more](../Operators/sequencer/select_more.md) | Select more strips adjacent to the current selection |
| [bpy.ops.sequencer.select_side](../Operators/sequencer/select_side.md) | Select strips on the nominated side of the selected strips |
| [bpy.ops.sequencer.select_side_of_frame](../Operators/sequencer/select_side_of_frame.md) | Select strips relative to the current frame |
| [bpy.ops.sequencer.set_range_to_strips](../Operators/sequencer/set_range_to_strips.md) | Set the frame range to the selected strips start and end |
| [bpy.ops.sequencer.slip](../Operators/sequencer/slip.md) | Slip the contents of selected strips |
| [bpy.ops.sequencer.snap](../Operators/sequencer/snap.md) | Frame where selected strips will be snapped |
| [bpy.ops.sequencer.sound_strip_add](../Operators/sequencer/sound_strip_add.md) | Add a sound strip to the sequencer |
| [bpy.ops.sequencer.split](../Operators/sequencer/split.md) | Split the selected strips in two |
| [bpy.ops.sequencer.split_multicam](../Operators/sequencer/split_multicam.md) | Split multicam strip and select camera |
| [bpy.ops.sequencer.strip_color_tag_set](../Operators/sequencer/strip_color_tag_set.md) | Set a color tag for the selected strips |
| [bpy.ops.sequencer.strip_jump](../Operators/sequencer/strip_jump.md) | Move frame to previous edit point |
| [bpy.ops.sequencer.strip_modifier_add](../Operators/sequencer/strip_modifier_add.md) | Add a modifier to the strip |
| [bpy.ops.sequencer.strip_modifier_copy](../Operators/sequencer/strip_modifier_copy.md) | Copy modifiers of the active strip to all selected strips |
| [bpy.ops.sequencer.strip_modifier_equalizer_redefine](../Operators/sequencer/strip_modifier_equalizer_redefine.md) | Redefine equalizer graphs |
| [bpy.ops.sequencer.strip_modifier_move](../Operators/sequencer/strip_modifier_move.md) | Move modifier up and down in the stack |
| [bpy.ops.sequencer.strip_modifier_remove](../Operators/sequencer/strip_modifier_remove.md) | Remove a modifier from the strip |
| [bpy.ops.sequencer.strip_transform_clear](../Operators/sequencer/strip_transform_clear.md) | Reset image transformation to default value |
| [bpy.ops.sequencer.swap](../Operators/sequencer/swap.md) | Swap active strip with strip to the right or left |
| [bpy.ops.sequencer.swap_data](../Operators/sequencer/swap_data.md) | Swap 2 sequencer strips |
| [bpy.ops.sequencer.swap_inputs](../Operators/sequencer/swap_inputs.md) | Swap the two inputs of the effect strip |
| [bpy.ops.sequencer.text_cursor_move](../Operators/sequencer/text_cursor_move.md) | Move cursor in text |
| [bpy.ops.sequencer.text_cursor_set](../Operators/sequencer/text_cursor_set.md) | Set cursor position in text |
| [bpy.ops.sequencer.text_delete](../Operators/sequencer/text_delete.md) | Delete text at cursor position |
| [bpy.ops.sequencer.text_edit_copy](../Operators/sequencer/text_edit_copy.md) | Copy text to clipboard |
| [bpy.ops.sequencer.text_edit_cut](../Operators/sequencer/text_edit_cut.md) | Cut text to clipboard |
| [bpy.ops.sequencer.text_edit_paste](../Operators/sequencer/text_edit_paste.md) | Paste text to clipboard |
| [bpy.ops.sequencer.text_insert](../Operators/sequencer/text_insert.md) | Insert text at cursor position |
| [bpy.ops.sequencer.text_line_break](../Operators/sequencer/text_line_break.md) | Insert line break at cursor position |
| [bpy.ops.sequencer.unlock](../Operators/sequencer/unlock.md) | Unlock strips so they can be transformed |
| [bpy.ops.sequencer.unmute](../Operators/sequencer/unmute.md) | Unmute (un)selected strips |
| [bpy.ops.sequencer.view_all](../Operators/sequencer/view_all.md) | View all the strips in the sequencer |
| [bpy.ops.sequencer.view_all_preview](../Operators/sequencer/view_all_preview.md) | Zoom preview to fit in the area |
| [bpy.ops.sequencer.view_frame](../Operators/sequencer/view_frame.md) | Move the view to the current frame |
| [bpy.ops.sequencer.view_ghost_border](../Operators/sequencer/view_ghost_border.md) | Set the boundaries of the border used for offset view |
| [bpy.ops.sequencer.view_selected](../Operators/sequencer/view_selected.md) | Zoom the sequencer on the selected strips |
| [bpy.ops.sequencer.view_zoom_ratio](../Operators/sequencer/view_zoom_ratio.md) | Change zoom ratio of sequencer preview |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.sequencer.change_effect_input` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.sequencer.change_effect_type` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.sequencer.change_path` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.sequencer.rename_channel` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.sequencer.retiming_reset` | Reset strip retiming | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.sequencer.strip_transform_fit` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.sequencer.text_deselect_all` | Deselect all characters | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.sequencer.text_edit_mode_toggle` | Toggle text editing | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.sequencer.text_select_all` | Select all characters | Sparse description below four words and no parameter description at least four words; namespace row only. |
