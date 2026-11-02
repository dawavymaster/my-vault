---
title: "Blender operators — screen"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# screen operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.screen.actionzone](../Operators/screen/actionzone.md) | Handle area action zones for mouse actions/gestures |
| [bpy.ops.screen.animation_cancel](../Operators/screen/animation_cancel.md) | Cancel animation, returning to the original frame |
| [bpy.ops.screen.animation_play](../Operators/screen/animation_play.md) | Play animation |
| [bpy.ops.screen.animation_step](../Operators/screen/animation_step.md) | Step through animation by position |
| [bpy.ops.screen.area_dupli](../Operators/screen/area_dupli.md) | Duplicate selected area into new window |
| [bpy.ops.screen.area_join](../Operators/screen/area_join.md) | Join selected areas into new window |
| [bpy.ops.screen.area_move](../Operators/screen/area_move.md) | Move selected area edges |
| [bpy.ops.screen.area_options](../Operators/screen/area_options.md) | Operations for splitting and merging |
| [bpy.ops.screen.area_split](../Operators/screen/area_split.md) | Split selected area into new windows |
| [bpy.ops.screen.area_swap](../Operators/screen/area_swap.md) | Swap selected areas screen positions |
| [bpy.ops.screen.back_to_previous](../Operators/screen/back_to_previous.md) | Revert back to the original screen layout, before fullscreen area overlay |
| [bpy.ops.screen.drivers_editor_show](../Operators/screen/drivers_editor_show.md) | Show drivers editor in a separate window |
| [bpy.ops.screen.frame_jump](../Operators/screen/frame_jump.md) | Jump to first/last frame in frame range |
| [bpy.ops.screen.frame_offset](../Operators/screen/frame_offset.md) | Move current frame forward/backward by a given number |
| [bpy.ops.screen.header_toggle_menus](../Operators/screen/header_toggle_menus.md) | Expand or collapse the header pulldown menus |
| [bpy.ops.screen.info_log_show](../Operators/screen/info_log_show.md) | Show info log in a separate window |
| [bpy.ops.screen.keyframe_jump](../Operators/screen/keyframe_jump.md) | Jump to previous/next keyframe |
| [bpy.ops.screen.marker_jump](../Operators/screen/marker_jump.md) | Jump to previous/next marker |
| [bpy.ops.screen.new](../Operators/screen/new.md) | Add a new screen |
| [bpy.ops.screen.redo_last](../Operators/screen/redo_last.md) | Display parameters for last action performed |
| [bpy.ops.screen.region_blend](../Operators/screen/region_blend.md) | Blend in and out overlapping region |
| [bpy.ops.screen.region_context_menu](../Operators/screen/region_context_menu.md) | Display region context menu |
| [bpy.ops.screen.region_flip](../Operators/screen/region_flip.md) | Toggle the region's alignment (left/right or top/bottom) |
| [bpy.ops.screen.region_quadview](../Operators/screen/region_quadview.md) | Split selected area into camera, front, right, and top views |
| [bpy.ops.screen.region_toggle](../Operators/screen/region_toggle.md) | Hide or unhide the region |
| [bpy.ops.screen.repeat_history](../Operators/screen/repeat_history.md) | Display menu for previous actions performed |
| [bpy.ops.screen.screen_full_area](../Operators/screen/screen_full_area.md) | Toggle display selected area as fullscreen/maximized |
| [bpy.ops.screen.screen_set](../Operators/screen/screen_set.md) | Cycle through available screens |
| [bpy.ops.screen.screenshot](../Operators/screen/screenshot.md) | Capture a picture of the whole Blender window |
| [bpy.ops.screen.screenshot_area](../Operators/screen/screenshot_area.md) | Capture a picture of an editor |
| [bpy.ops.screen.space_context_cycle](../Operators/screen/space_context_cycle.md) | Cycle through the editor context by activating the next/previous one |
| [bpy.ops.screen.space_type_set_or_cycle](../Operators/screen/space_type_set_or_cycle.md) | Set the space type or cycle subtype |
| [bpy.ops.screen.spacedata_cleanup](../Operators/screen/spacedata_cleanup.md) | Remove unused settings for invisible editors |
| [bpy.ops.screen.userpref_show](../Operators/screen/userpref_show.md) | Edit user preferences and system settings |
| [bpy.ops.screen.workspace_cycle](../Operators/screen/workspace_cycle.md) | Cycle through workspaces |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.screen.area_close` | Close selected area | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.screen.delete` | Delete active screen | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.screen.region_scale` | Scale selected area | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.screen.repeat_last` | Repeat last action | Sparse description below four words and no parameter description at least four words; namespace row only. |
