---
title: "Blender operators — console"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# console operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.console.autocomplete](../Operators/console/autocomplete.md) | Evaluate the namespace up until the cursor and give a list of options or complete the name if there is only one |
| [bpy.ops.console.banner](../Operators/console/banner.md) | Print a message when the terminal initializes |
| [bpy.ops.console.clear](../Operators/console/clear.md) | Clear text by type |
| [bpy.ops.console.clear_line](../Operators/console/clear_line.md) | Clear the line and store in history |
| [bpy.ops.console.copy](../Operators/console/copy.md) | Copy selected text to clipboard |
| [bpy.ops.console.copy_as_script](../Operators/console/copy_as_script.md) | Copy the console contents for use in a script |
| [bpy.ops.console.delete](../Operators/console/delete.md) | Delete text by cursor position |
| [bpy.ops.console.execute](../Operators/console/execute.md) | Execute the current console line as a Python expression |
| [bpy.ops.console.history_append](../Operators/console/history_append.md) | Append history at cursor position |
| [bpy.ops.console.indent](../Operators/console/indent.md) | Add 4 spaces at line beginning |
| [bpy.ops.console.indent_or_autocomplete](../Operators/console/indent_or_autocomplete.md) | Indent selected text or autocomplete |
| [bpy.ops.console.insert](../Operators/console/insert.md) | Insert text at cursor position |
| [bpy.ops.console.language](../Operators/console/language.md) | Set the current language for this console |
| [bpy.ops.console.move](../Operators/console/move.md) | Move cursor position |
| [bpy.ops.console.paste](../Operators/console/paste.md) | Paste text from clipboard |
| [bpy.ops.console.scrollback_append](../Operators/console/scrollback_append.md) | Append scrollback text by type |
| [bpy.ops.console.select_all](../Operators/console/select_all.md) | Select all the text |
| [bpy.ops.console.select_set](../Operators/console/select_set.md) | Set the console selection |
| [bpy.ops.console.select_word](../Operators/console/select_word.md) | Select word at cursor position |
| [bpy.ops.console.unindent](../Operators/console/unindent.md) | Delete 4 spaces from line beginning |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.console.history_cycle` | Cycle through history | Sparse description below four words and no parameter description at least four words; namespace row only. |
