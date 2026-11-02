---
title: "Blender operators — font"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# font operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.font.case_set](../Operators/font/case_set.md) | Set font case |
| [bpy.ops.font.change_character](../Operators/font/change_character.md) | Change font character code |
| [bpy.ops.font.change_spacing](../Operators/font/change_spacing.md) | Change font spacing |
| [bpy.ops.font.delete](../Operators/font/delete.md) | Delete text by cursor position |
| [bpy.ops.font.line_break](../Operators/font/line_break.md) | Insert line break at cursor position |
| [bpy.ops.font.move](../Operators/font/move.md) | Move cursor to position type |
| [bpy.ops.font.move_select](../Operators/font/move_select.md) | Move the cursor while selecting |
| [bpy.ops.font.open](../Operators/font/open.md) | Load a new font from a file |
| [bpy.ops.font.select_word](../Operators/font/select_word.md) | Select word under cursor |
| [bpy.ops.font.style_set](../Operators/font/style_set.md) | Set font style |
| [bpy.ops.font.style_toggle](../Operators/font/style_toggle.md) | Toggle font style |
| [bpy.ops.font.text_copy](../Operators/font/text_copy.md) | Copy selected text to clipboard |
| [bpy.ops.font.text_cut](../Operators/font/text_cut.md) | Cut selected text to clipboard |
| [bpy.ops.font.text_insert](../Operators/font/text_insert.md) | Insert text at cursor position |
| [bpy.ops.font.text_paste](../Operators/font/text_paste.md) | Paste text from clipboard |
| [bpy.ops.font.text_paste_from_file](../Operators/font/text_paste_from_file.md) | Paste contents from file |
| [bpy.ops.font.textbox_add](../Operators/font/textbox_add.md) | Add a new text box |
| [bpy.ops.font.textbox_remove](../Operators/font/textbox_remove.md) | Remove the text box |
| [bpy.ops.font.unlink](../Operators/font/unlink.md) | Unlink active font data-block |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.font.case_toggle` | Toggle font case | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.font.select_all` | Select all text | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.font.selection_set` | Set cursor selection | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.font.text_insert_unicode` | Insert Unicode Character | Sparse description below four words and no parameter description at least four words; namespace row only. |
