---
title: "Blender operators — armature"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# armature operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.armature.align](../Operators/armature/align.md) | Align selected bones to the active bone (or to their parent) |
| [bpy.ops.armature.assign_to_collection](../Operators/armature/assign_to_collection.md) | Assign all selected bones to a collection, or unassign them, depending on whether the active bone is already assigned or not |
| [bpy.ops.armature.autoside_names](../Operators/armature/autoside_names.md) | Automatically renames the selected bones according to which side of the target axis they fall on |
| [bpy.ops.armature.bone_primitive_add](../Operators/armature/bone_primitive_add.md) | Add a new bone located at the 3D cursor |
| [bpy.ops.armature.calculate_roll](../Operators/armature/calculate_roll.md) | Automatically fix alignment of select bones' axes |
| [bpy.ops.armature.click_extrude](../Operators/armature/click_extrude.md) | Create a new bone going from the last selected joint to the mouse position |
| [bpy.ops.armature.collection_add](../Operators/armature/collection_add.md) | Add a new bone collection |
| [bpy.ops.armature.collection_assign](../Operators/armature/collection_assign.md) | Add selected bones to the chosen bone collection |
| [bpy.ops.armature.collection_create_and_assign](../Operators/armature/collection_create_and_assign.md) | Create a new bone collection and assign all selected bones |
| [bpy.ops.armature.collection_deselect](../Operators/armature/collection_deselect.md) | Deselect bones of active Bone Collection |
| [bpy.ops.armature.collection_move](../Operators/armature/collection_move.md) | Change position of active Bone Collection in list of Bone collections |
| [bpy.ops.armature.collection_remove](../Operators/armature/collection_remove.md) | Remove the active bone collection |
| [bpy.ops.armature.collection_remove_unused](../Operators/armature/collection_remove_unused.md) | Remove all bone collections that have neither bones nor children. This is done recursively, so bone collections that only have unused children are also removed |
| [bpy.ops.armature.collection_select](../Operators/armature/collection_select.md) | Select bones in active Bone Collection |
| [bpy.ops.armature.collection_show_all](../Operators/armature/collection_show_all.md) | Show all bone collections |
| [bpy.ops.armature.collection_unassign](../Operators/armature/collection_unassign.md) | Remove selected bones from the active bone collection |
| [bpy.ops.armature.collection_unassign_named](../Operators/armature/collection_unassign_named.md) | Unassign the named bone from this bone collection |
| [bpy.ops.armature.collection_unsolo_all](../Operators/armature/collection_unsolo_all.md) | Clear the 'solo' setting on all bone collections |
| [bpy.ops.armature.copy_bone_color_to_selected](../Operators/armature/copy_bone_color_to_selected.md) | Copy the bone color of the active bone to all selected bones |
| [bpy.ops.armature.delete](../Operators/armature/delete.md) | Remove selected bones from the armature |
| [bpy.ops.armature.dissolve](../Operators/armature/dissolve.md) | Dissolve selected bones from the armature |
| [bpy.ops.armature.duplicate](../Operators/armature/duplicate.md) | Make copies of the selected bones within the same armature |
| [bpy.ops.armature.duplicate_move](../Operators/armature/duplicate_move.md) | Make copies of the selected bones within the same armature and move them |
| [bpy.ops.armature.extrude](../Operators/armature/extrude.md) | Create new bones from the selected joints |
| [bpy.ops.armature.extrude_forked](../Operators/armature/extrude_forked.md) | Create new bones from the selected joints and move them |
| [bpy.ops.armature.extrude_move](../Operators/armature/extrude_move.md) | Create new bones from the selected joints and move them |
| [bpy.ops.armature.fill](../Operators/armature/fill.md) | Add bone between selected joint(s) and/or 3D cursor |
| [bpy.ops.armature.flip_names](../Operators/armature/flip_names.md) | Flips (and corrects) the axis suffixes of the names of selected bones |
| [bpy.ops.armature.hide](../Operators/armature/hide.md) | Tag selected bones to not be visible in Edit Mode |
| [bpy.ops.armature.move_to_collection](../Operators/armature/move_to_collection.md) | Move bones to a collection |
| [bpy.ops.armature.parent_clear](../Operators/armature/parent_clear.md) | Remove the parent-child relationship between selected bones and their parents |
| [bpy.ops.armature.parent_set](../Operators/armature/parent_set.md) | Set the active bone as the parent of the selected bones |
| [bpy.ops.armature.reveal](../Operators/armature/reveal.md) | Reveal all bones hidden in Edit Mode |
| [bpy.ops.armature.roll_clear](../Operators/armature/roll_clear.md) | Clear roll for selected bones |
| [bpy.ops.armature.select_all](../Operators/armature/select_all.md) | Toggle selection status of all bones |
| [bpy.ops.armature.select_hierarchy](../Operators/armature/select_hierarchy.md) | Select immediate parent/children of selected bones |
| [bpy.ops.armature.select_less](../Operators/armature/select_less.md) | Deselect those bones at the boundary of each selection region |
| [bpy.ops.armature.select_linked](../Operators/armature/select_linked.md) | Select all bones linked by parent/child connections to the current selection |
| [bpy.ops.armature.select_linked_pick](../Operators/armature/select_linked_pick.md) | (De)select bones linked by parent/child connections under the mouse cursor |
| [bpy.ops.armature.select_mirror](../Operators/armature/select_mirror.md) | Mirror the bone selection |
| [bpy.ops.armature.select_more](../Operators/armature/select_more.md) | Select those bones connected to the initial selection |
| [bpy.ops.armature.select_similar](../Operators/armature/select_similar.md) | Select similar bones by property types |
| [bpy.ops.armature.separate](../Operators/armature/separate.md) | Isolate selected bones into a separate armature |
| [bpy.ops.armature.shortest_path_pick](../Operators/armature/shortest_path_pick.md) | Select shortest path between two bones |
| [bpy.ops.armature.split](../Operators/armature/split.md) | Split off selected bones from connected unselected bones |
| [bpy.ops.armature.subdivide](../Operators/armature/subdivide.md) | Break selected bones into chains of smaller bones |
| [bpy.ops.armature.switch_direction](../Operators/armature/switch_direction.md) | Change the direction that a chain of bones points in (head and tail swap) |
| [bpy.ops.armature.symmetrize](../Operators/armature/symmetrize.md) | Enforce symmetry, make copies of the selection or use existing |
