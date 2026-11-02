---
title: "Blender operators — pose"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# pose operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.pose.armature_apply](../Operators/pose/armature_apply.md) | Apply the current pose as the new rest pose |
| [bpy.ops.pose.autoside_names](../Operators/pose/autoside_names.md) | Automatically renames the selected bones according to which side of the target axis they fall on |
| [bpy.ops.pose.blend_to_neighbor](../Operators/pose/blend_to_neighbor.md) | Blend from current position to previous or next keyframe |
| [bpy.ops.pose.blend_with_rest](../Operators/pose/blend_with_rest.md) | Make the current pose more similar to, or further away from, the rest pose |
| [bpy.ops.pose.breakdown](../Operators/pose/breakdown.md) | Create a suitable breakdown pose on the current frame |
| [bpy.ops.pose.constraint_add](../Operators/pose/constraint_add.md) | Add a constraint to the active bone |
| [bpy.ops.pose.constraint_add_with_targets](../Operators/pose/constraint_add_with_targets.md) | Add a constraint to the active bone, with target (where applicable) set to the selected Objects/Bones |
| [bpy.ops.pose.constraints_clear](../Operators/pose/constraints_clear.md) | Clear all constraints from the selected bones |
| [bpy.ops.pose.constraints_copy](../Operators/pose/constraints_copy.md) | Copy constraints to other selected bones |
| [bpy.ops.pose.copy](../Operators/pose/copy.md) | Copy the current pose of the selected bones to the internal clipboard |
| [bpy.ops.pose.flip_names](../Operators/pose/flip_names.md) | Flips (and corrects) the axis suffixes of the names of selected bones |
| [bpy.ops.pose.hide](../Operators/pose/hide.md) | Tag selected bones to not be visible in Pose Mode |
| [bpy.ops.pose.ik_add](../Operators/pose/ik_add.md) | Add IK Constraint to the active Bone |
| [bpy.ops.pose.ik_clear](../Operators/pose/ik_clear.md) | Remove all IK Constraints from selected bones |
| [bpy.ops.pose.loc_clear](../Operators/pose/loc_clear.md) | Reset locations of selected bones to their default values |
| [bpy.ops.pose.paste](../Operators/pose/paste.md) | Paste the stored pose on to the current pose |
| [bpy.ops.pose.paths_calculate](../Operators/pose/paths_calculate.md) | Calculate paths for the selected bones |
| [bpy.ops.pose.paths_range_update](../Operators/pose/paths_range_update.md) | Update frame range for motion paths from the Scene's current frame range |
| [bpy.ops.pose.paths_update](../Operators/pose/paths_update.md) | Recalculate paths for bones that already have them |
| [bpy.ops.pose.propagate](../Operators/pose/propagate.md) | Copy selected aspects of the current pose to subsequent poses already keyframed |
| [bpy.ops.pose.push](../Operators/pose/push.md) | Exaggerate the current pose in regards to the breakdown pose |
| [bpy.ops.pose.quaternions_flip](../Operators/pose/quaternions_flip.md) | Flip quaternion values to achieve desired rotations, while maintaining the same orientations |
| [bpy.ops.pose.relax](../Operators/pose/relax.md) | Make the current pose more similar to its breakdown pose |
| [bpy.ops.pose.reveal](../Operators/pose/reveal.md) | Reveal all bones hidden in Pose Mode |
| [bpy.ops.pose.rot_clear](../Operators/pose/rot_clear.md) | Reset rotations of selected bones to their default values |
| [bpy.ops.pose.rotation_mode_set](../Operators/pose/rotation_mode_set.md) | Set the rotation representation used by selected bones |
| [bpy.ops.pose.scale_clear](../Operators/pose/scale_clear.md) | Reset scaling of selected bones to their default values |
| [bpy.ops.pose.select_all](../Operators/pose/select_all.md) | Toggle selection status of all bones |
| [bpy.ops.pose.select_constraint_target](../Operators/pose/select_constraint_target.md) | Select bones used as targets for the currently selected bones |
| [bpy.ops.pose.select_grouped](../Operators/pose/select_grouped.md) | Select all visible bones grouped by similar properties |
| [bpy.ops.pose.select_hierarchy](../Operators/pose/select_hierarchy.md) | Select immediate parent/children of selected bones |
| [bpy.ops.pose.select_linked](../Operators/pose/select_linked.md) | Select all bones linked by parent/child connections to the current selection |
| [bpy.ops.pose.select_linked_pick](../Operators/pose/select_linked_pick.md) | Select bones linked by parent/child connections under the mouse cursor |
| [bpy.ops.pose.select_mirror](../Operators/pose/select_mirror.md) | Mirror the bone selection |
| [bpy.ops.pose.select_parent](../Operators/pose/select_parent.md) | Select bones that are parents of the currently selected bones |
| [bpy.ops.pose.selection_set_add](../Operators/pose/selection_set_add.md) | Create a new empty Selection Set |
| [bpy.ops.pose.selection_set_add_and_assign](../Operators/pose/selection_set_add_and_assign.md) | Create a new Selection Set with the currently selected bones |
| [bpy.ops.pose.selection_set_assign](../Operators/pose/selection_set_assign.md) | Add selected bones to Selection Set |
| [bpy.ops.pose.selection_set_copy](../Operators/pose/selection_set_copy.md) | Copy the selected Selection Set(s) to the clipboard |
| [bpy.ops.pose.selection_set_delete_all](../Operators/pose/selection_set_delete_all.md) | Remove all Selection Sets from this Armature |
| [bpy.ops.pose.selection_set_deselect](../Operators/pose/selection_set_deselect.md) | Remove Selection Set bones from current selection |
| [bpy.ops.pose.selection_set_move](../Operators/pose/selection_set_move.md) | Move the active Selection Set up/down the list of sets |
| [bpy.ops.pose.selection_set_paste](../Operators/pose/selection_set_paste.md) | Add new Selection Set(s) from the clipboard |
| [bpy.ops.pose.selection_set_remove](../Operators/pose/selection_set_remove.md) | Remove a Selection Set from this Armature |
| [bpy.ops.pose.selection_set_remove_bones](../Operators/pose/selection_set_remove_bones.md) | Remove the selected bones from all Selection Sets |
| [bpy.ops.pose.selection_set_select](../Operators/pose/selection_set_select.md) | Select the bones from this Selection Set |
| [bpy.ops.pose.selection_set_unassign](../Operators/pose/selection_set_unassign.md) | Remove selected bones from Selection Set |
| [bpy.ops.pose.transforms_clear](../Operators/pose/transforms_clear.md) | Reset location, rotation, and scaling of selected bones to their default values |
| [bpy.ops.pose.user_transforms_clear](../Operators/pose/user_transforms_clear.md) | Reset pose bone transforms to keyframed state |
| [bpy.ops.pose.visual_transform_apply](../Operators/pose/visual_transform_apply.md) | Apply final constrained position of pose bones to their transform |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.pose.paths_clear` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
