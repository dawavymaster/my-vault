---
title: "Blender operators — text"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# text operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.text.autocomplete](../Operators/text/autocomplete.md) | Show a list of used text in the open document |
| [bpy.ops.text.convert_whitespace](../Operators/text/convert_whitespace.md) | Convert whitespaces by type |
| [bpy.ops.text.copy](../Operators/text/copy.md) | Copy selected text to clipboard |
| [bpy.ops.text.cut](../Operators/text/cut.md) | Cut selected text to clipboard |
| [bpy.ops.text.delete](../Operators/text/delete.md) | Delete text by cursor position |
| [bpy.ops.text.duplicate_line](../Operators/text/duplicate_line.md) | Duplicate the current line |
| [bpy.ops.text.find_set_selected](../Operators/text/find_set_selected.md) | Find specified text and set as selected |
| [bpy.ops.text.indent_or_autocomplete](../Operators/text/indent_or_autocomplete.md) | Indent selected text or autocomplete |
| [bpy.ops.text.insert](../Operators/text/insert.md) | Insert text at cursor position |
| [bpy.ops.text.jump](../Operators/text/jump.md) | Jump cursor to line |
| [bpy.ops.text.jump_to_file_at_point](../Operators/text/jump_to_file_at_point.md) | Jump to a file for the text editor |
| [bpy.ops.text.line_break](../Operators/text/line_break.md) | Insert line break at cursor position |
| [bpy.ops.text.line_number](../Operators/text/line_number.md) | The current line number |
| [bpy.ops.text.make_internal](../Operators/text/make_internal.md) | Make active text file internal |
| [bpy.ops.text.move](../Operators/text/move.md) | Move cursor to position type |
| [bpy.ops.text.move_lines](../Operators/text/move_lines.md) | Move the currently selected line(s) up/down |
| [bpy.ops.text.move_select](../Operators/text/move_select.md) | Move the cursor while selecting |
| [bpy.ops.text.new](../Operators/text/new.md) | Create a new text data-block |
| [bpy.ops.text.open](../Operators/text/open.md) | Open a new text data-block |
| [bpy.ops.text.overwrite_toggle](../Operators/text/overwrite_toggle.md) | Toggle overwrite while typing |
| [bpy.ops.text.paste](../Operators/text/paste.md) | Paste text from clipboard |
| [bpy.ops.text.reload](../Operators/text/reload.md) | Reload active text data-block from its file |
| [bpy.ops.text.replace](../Operators/text/replace.md) | Replace text with the specified text |
| [bpy.ops.text.replace_set_selected](../Operators/text/replace_set_selected.md) | Replace text with specified text and set as selected |
| [bpy.ops.text.resolve_conflict](../Operators/text/resolve_conflict.md) | When external text is out of sync, resolve the conflict |
| [bpy.ops.text.save](../Operators/text/save.md) | Save active text data-block |
| [bpy.ops.text.save_as](../Operators/text/save_as.md) | Save active text file with options |
| [bpy.ops.text.select_line](../Operators/text/select_line.md) | Select text by line |
| [bpy.ops.text.select_word](../Operators/text/select_word.md) | Select word under cursor |
| [bpy.ops.text.to_3d_object](../Operators/text/to_3d_object.md) | Create 3D text object from active text data-block |
| [bpy.ops.text.unlink](../Operators/text/unlink.md) | Unlink active text data-block |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.text.comment_toggle` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.text.cursor_set` | Set cursor position | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.text.find` | Find specified text | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.text.indent` | Indent selected text | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.text.refresh_pyconstraints` | Refresh all pyconstraints | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.text.run_script` | Run active script | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.text.scroll` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.text.scroll_bar` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.text.select_all` | Select all text | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.text.selection_set` | Set text selection | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.text.start_find` | Start searching text | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.text.unindent` | Unindent selected text | Sparse description below four words and no parameter description at least four words; namespace row only. |
