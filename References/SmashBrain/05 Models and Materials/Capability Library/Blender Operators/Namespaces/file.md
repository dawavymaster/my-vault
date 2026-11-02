---
title: "Blender operators — file"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# file operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.file.autopack_toggle](../Operators/file/autopack_toggle.md) | Automatically pack all external files into the .blend file |
| [bpy.ops.file.bookmark_add](../Operators/file/bookmark_add.md) | Add a bookmark for the selected/active directory |
| [bpy.ops.file.bookmark_cleanup](../Operators/file/bookmark_cleanup.md) | Delete all invalid bookmarks |
| [bpy.ops.file.bookmark_move](../Operators/file/bookmark_move.md) | Move the active bookmark up/down in the list |
| [bpy.ops.file.delete](../Operators/file/delete.md) | Move selected files to the trash or recycle bin |
| [bpy.ops.file.directory_new](../Operators/file/directory_new.md) | Create a new directory |
| [bpy.ops.file.edit_directory_path](../Operators/file/edit_directory_path.md) | Start editing directory field |
| [bpy.ops.file.external_operation](../Operators/file/external_operation.md) | Perform external operation on a file or folder |
| [bpy.ops.file.filenum](../Operators/file/filenum.md) | Increment number in filename |
| [bpy.ops.file.find_missing_files](../Operators/file/find_missing_files.md) | Try to find missing external files |
| [bpy.ops.file.hidedot](../Operators/file/hidedot.md) | Toggle hide hidden dot files |
| [bpy.ops.file.highlight](../Operators/file/highlight.md) | Highlight selected file(s) |
| [bpy.ops.file.make_paths_absolute](../Operators/file/make_paths_absolute.md) | Make all paths to external files absolute |
| [bpy.ops.file.make_paths_relative](../Operators/file/make_paths_relative.md) | Make all paths to external files relative to current .blend |
| [bpy.ops.file.mouse_execute](../Operators/file/mouse_execute.md) | Perform the current execute action for the file under the cursor (e.g. open the file) |
| [bpy.ops.file.next](../Operators/file/next.md) | Move to next folder |
| [bpy.ops.file.pack_all](../Operators/file/pack_all.md) | Pack all used external files into this .blend |
| [bpy.ops.file.pack_libraries](../Operators/file/pack_libraries.md) | Store all data-blocks linked from other .blend files in the current .blend file. Library references are preserved so the linked data-blocks can be unpacked again |
| [bpy.ops.file.parent](../Operators/file/parent.md) | Move to parent directory |
| [bpy.ops.file.previous](../Operators/file/previous.md) | Move to previous folder |
| [bpy.ops.file.refresh](../Operators/file/refresh.md) | Refresh the file list |
| [bpy.ops.file.rename](../Operators/file/rename.md) | Rename file or file directory |
| [bpy.ops.file.report_missing_files](../Operators/file/report_missing_files.md) | Report all missing external files |
| [bpy.ops.file.select](../Operators/file/select.md) | Handle mouse clicks to select and activate items |
| [bpy.ops.file.select_all](../Operators/file/select_all.md) | Select or deselect all files |
| [bpy.ops.file.select_bookmark](../Operators/file/select_bookmark.md) | Select a bookmarked directory |
| [bpy.ops.file.select_box](../Operators/file/select_box.md) | Activate/select the file(s) contained in the border |
| [bpy.ops.file.select_walk](../Operators/file/select_walk.md) | Select/Deselect files by walking through them |
| [bpy.ops.file.smoothscroll](../Operators/file/smoothscroll.md) | Smooth scroll to make editable file visible |
| [bpy.ops.file.sort_column_ui_context](../Operators/file/sort_column_ui_context.md) | Change sorting to use column under cursor |
| [bpy.ops.file.start_filter](../Operators/file/start_filter.md) | Start entering filter text |
| [bpy.ops.file.unpack_all](../Operators/file/unpack_all.md) | Unpack all files packed into this .blend to external ones |
| [bpy.ops.file.unpack_item](../Operators/file/unpack_item.md) | Unpack this file to an external file |
| [bpy.ops.file.unpack_libraries](../Operators/file/unpack_libraries.md) | Restore all packed linked data-blocks to their original locations |
| [bpy.ops.file.view_selected](../Operators/file/view_selected.md) | Scroll the selected files into view |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.file.bookmark_delete` | Delete selected bookmark | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.file.cancel` | Cancel file operation | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.file.execute` | Execute selected file | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.file.filepath_drop` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.file.reset_recent` | Reset recent files | Sparse description below four words and no parameter description at least four words; namespace row only. |
