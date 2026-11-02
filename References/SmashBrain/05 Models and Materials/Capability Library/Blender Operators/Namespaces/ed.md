---
title: "Blender operators — ed"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# ed operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.ed.flush_edits](../Operators/ed/flush_edits.md) | Flush edit data from active editing modes |
| [bpy.ops.ed.lib_id_fake_user_toggle](../Operators/ed/lib_id_fake_user_toggle.md) | Save this data-block even if it has no users |
| [bpy.ops.ed.lib_id_generate_preview](../Operators/ed/lib_id_generate_preview.md) | Create an automatic preview for the selected data-block |
| [bpy.ops.ed.lib_id_generate_preview_from_object](../Operators/ed/lib_id_generate_preview_from_object.md) | Create a preview for this asset by rendering the active object |
| [bpy.ops.ed.lib_id_load_custom_preview](../Operators/ed/lib_id_load_custom_preview.md) | Choose an image to help identify the data-block visually |
| [bpy.ops.ed.lib_id_override_editable_toggle](../Operators/ed/lib_id_override_editable_toggle.md) | Set if this library override data-block can be edited |
| [bpy.ops.ed.lib_id_remove_preview](../Operators/ed/lib_id_remove_preview.md) | Remove the preview of this data-block |
| [bpy.ops.ed.lib_id_unlink](../Operators/ed/lib_id_unlink.md) | Remove a usage of a data-block, clearing the assignment |
| [bpy.ops.ed.undo_history](../Operators/ed/undo_history.md) | Redo specific action in history |
| [bpy.ops.ed.undo_push](../Operators/ed/undo_push.md) | Add an undo state (internal use only) |
| [bpy.ops.ed.undo_redo](../Operators/ed/undo_redo.md) | Undo and redo previous action |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.ed.redo` | Redo previous action | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.ed.undo` | Undo previous action | Sparse description below four words and no parameter description at least four words; namespace row only. |
