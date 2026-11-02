---
title: "Blender operators — outliner"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# outliner operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.outliner.action_set](../Operators/outliner/action_set.md) | Change the active action used |
| [bpy.ops.outliner.clear_filter](../Operators/outliner/clear_filter.md) | Clear the search filter |
| [bpy.ops.outliner.collection_color_tag_set](../Operators/outliner/collection_color_tag_set.md) | Set a color tag for the selected collections |
| [bpy.ops.outliner.collection_disable](../Operators/outliner/collection_disable.md) | Disable viewport display in the view layers |
| [bpy.ops.outliner.collection_disable_render](../Operators/outliner/collection_disable_render.md) | Do not render this collection |
| [bpy.ops.outliner.collection_drop](../Operators/outliner/collection_drop.md) | Drag to move to collection in Outliner |
| [bpy.ops.outliner.collection_duplicate](../Operators/outliner/collection_duplicate.md) | Recursively duplicate the collection, all its children, objects and object data |
| [bpy.ops.outliner.collection_duplicate_linked](../Operators/outliner/collection_duplicate_linked.md) | Recursively duplicate the collection, all its children and objects, with linked object data |
| [bpy.ops.outliner.collection_enable](../Operators/outliner/collection_enable.md) | Enable viewport display in the view layers |
| [bpy.ops.outliner.collection_exclude_clear](../Operators/outliner/collection_exclude_clear.md) | Include collection in the active view layer |
| [bpy.ops.outliner.collection_exclude_set](../Operators/outliner/collection_exclude_set.md) | Exclude collection from the active view layer |
| [bpy.ops.outliner.collection_hide](../Operators/outliner/collection_hide.md) | Hide the collection in this view layer |
| [bpy.ops.outliner.collection_hide_inside](../Operators/outliner/collection_hide_inside.md) | Hide all the objects and collections inside the collection |
| [bpy.ops.outliner.collection_hierarchy_delete](../Operators/outliner/collection_hierarchy_delete.md) | Delete selected collection hierarchies |
| [bpy.ops.outliner.collection_holdout_clear](../Operators/outliner/collection_holdout_clear.md) | Clear masking of collection in the active view layer |
| [bpy.ops.outliner.collection_holdout_set](../Operators/outliner/collection_holdout_set.md) | Mask collection in the active view layer |
| [bpy.ops.outliner.collection_indirect_only_clear](../Operators/outliner/collection_indirect_only_clear.md) | Clear collection contributing only indirectly in the view layer |
| [bpy.ops.outliner.collection_indirect_only_set](../Operators/outliner/collection_indirect_only_set.md) | Set collection to only contribute indirectly (through shadows and reflections) in the view layer |
| [bpy.ops.outliner.collection_instance](../Operators/outliner/collection_instance.md) | Instance selected collections to active scene |
| [bpy.ops.outliner.collection_isolate](../Operators/outliner/collection_isolate.md) | Hide all but this collection and its parents |
| [bpy.ops.outliner.collection_link](../Operators/outliner/collection_link.md) | Link selected collections to active scene |
| [bpy.ops.outliner.collection_new](../Operators/outliner/collection_new.md) | Add a new collection inside selected collection |
| [bpy.ops.outliner.collection_objects_deselect](../Operators/outliner/collection_objects_deselect.md) | Deselect objects in collection |
| [bpy.ops.outliner.collection_objects_select](../Operators/outliner/collection_objects_select.md) | Select objects in collection |
| [bpy.ops.outliner.collection_show](../Operators/outliner/collection_show.md) | Show the collection in this view layer |
| [bpy.ops.outliner.collection_show_inside](../Operators/outliner/collection_show_inside.md) | Show all the objects and collections inside the collection |
| [bpy.ops.outliner.datastack_drop](../Operators/outliner/datastack_drop.md) | Copy or reorder modifiers, constraints, and effects |
| [bpy.ops.outliner.delete](../Operators/outliner/delete.md) | Delete selected objects and collections |
| [bpy.ops.outliner.drivers_add_selected](../Operators/outliner/drivers_add_selected.md) | Add drivers to selected items |
| [bpy.ops.outliner.drivers_delete_selected](../Operators/outliner/drivers_delete_selected.md) | Delete drivers assigned to selected items |
| [bpy.ops.outliner.expanded_toggle](../Operators/outliner/expanded_toggle.md) | Expand/Collapse all items |
| [bpy.ops.outliner.hide](../Operators/outliner/hide.md) | Hide selected objects and collections |
| [bpy.ops.outliner.highlight_update](../Operators/outliner/highlight_update.md) | Update the item highlight based on the current mouse position |
| [bpy.ops.outliner.id_copy](../Operators/outliner/id_copy.md) | Copy the selected data-blocks to the internal clipboard |
| [bpy.ops.outliner.id_delete](../Operators/outliner/id_delete.md) | Delete the ID under cursor |
| [bpy.ops.outliner.id_operation](../Operators/outliner/id_operation.md) | General data-block management operations |
| [bpy.ops.outliner.id_paste](../Operators/outliner/id_paste.md) | Paste data-blocks from the internal clipboard |
| [bpy.ops.outliner.item_activate](../Operators/outliner/item_activate.md) | Handle mouse clicks to select and activate items |
| [bpy.ops.outliner.item_drag_drop](../Operators/outliner/item_drag_drop.md) | Drag and drop element to another place |
| [bpy.ops.outliner.item_openclose](../Operators/outliner/item_openclose.md) | Toggle whether item under cursor is enabled or closed |
| [bpy.ops.outliner.item_rename](../Operators/outliner/item_rename.md) | Rename the active element |
| [bpy.ops.outliner.keyingset_add_selected](../Operators/outliner/keyingset_add_selected.md) | Add selected items (blue-gray rows) to active Keying Set |
| [bpy.ops.outliner.keyingset_remove_selected](../Operators/outliner/keyingset_remove_selected.md) | Remove selected items (blue-gray rows) from active Keying Set |
| [bpy.ops.outliner.lib_relocate](../Operators/outliner/lib_relocate.md) | Relocate the library under cursor |
| [bpy.ops.outliner.liboverride_operation](../Operators/outliner/liboverride_operation.md) | Create, reset or clear library override hierarchies |
| [bpy.ops.outliner.liboverride_troubleshoot_operation](../Operators/outliner/liboverride_troubleshoot_operation.md) | Advanced operations over library override to help fix broken hierarchies |
| [bpy.ops.outliner.material_drop](../Operators/outliner/material_drop.md) | Drag material to object in Outliner |
| [bpy.ops.outliner.operation](../Operators/outliner/operation.md) | Context menu for item operations |
| [bpy.ops.outliner.orphans_manage](../Operators/outliner/orphans_manage.md) | Open a window to manage unused data |
| [bpy.ops.outliner.orphans_purge](../Operators/outliner/orphans_purge.md) | Clear all orphaned data-blocks without any users from the file |
| [bpy.ops.outliner.parent_clear](../Operators/outliner/parent_clear.md) | Drag to clear parent in Outliner |
| [bpy.ops.outliner.parent_drop](../Operators/outliner/parent_drop.md) | Drag to parent in Outliner |
| [bpy.ops.outliner.scene_drop](../Operators/outliner/scene_drop.md) | Drag object to scene in Outliner |
| [bpy.ops.outliner.scene_operation](../Operators/outliner/scene_operation.md) | Context menu for scene operations |
| [bpy.ops.outliner.scroll_page](../Operators/outliner/scroll_page.md) | Scroll page up or down |
| [bpy.ops.outliner.select_all](../Operators/outliner/select_all.md) | Toggle the Outliner selection of items |
| [bpy.ops.outliner.select_box](../Operators/outliner/select_box.md) | Use box selection to select tree elements |
| [bpy.ops.outliner.select_walk](../Operators/outliner/select_walk.md) | Use walk navigation to select tree elements |
| [bpy.ops.outliner.show_active](../Operators/outliner/show_active.md) | Open up the tree and adjust the view so that the active object is shown centered |
| [bpy.ops.outliner.show_hierarchy](../Operators/outliner/show_hierarchy.md) | Open all object entries and close all others |
| [bpy.ops.outliner.show_one_level](../Operators/outliner/show_one_level.md) | Expand/collapse all entries by one level |
| [bpy.ops.outliner.start_filter](../Operators/outliner/start_filter.md) | Start entering filter text |
| [bpy.ops.outliner.unhide_all](../Operators/outliner/unhide_all.md) | Unhide all objects and collections |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.outliner.animdata_operation` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.outliner.collection_enable_render` | Render the collection | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.outliner.constraint_operation` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.outliner.data_operation` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.outliner.id_remap` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.outliner.lib_operation` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.outliner.modifier_operation` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.outliner.object_operation` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
