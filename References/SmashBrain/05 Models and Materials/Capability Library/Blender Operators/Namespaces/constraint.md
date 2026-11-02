---
title: "Blender operators — constraint"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# constraint operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.constraint.add_target](../Operators/constraint/add_target.md) | Add a target to the constraint |
| [bpy.ops.constraint.apply](../Operators/constraint/apply.md) | Apply constraint and remove from the stack |
| [bpy.ops.constraint.childof_clear_inverse](../Operators/constraint/childof_clear_inverse.md) | Clear inverse correction for Child Of constraint |
| [bpy.ops.constraint.childof_set_inverse](../Operators/constraint/childof_set_inverse.md) | Set inverse correction for Child Of constraint |
| [bpy.ops.constraint.copy](../Operators/constraint/copy.md) | Duplicate constraint at the same position in the stack |
| [bpy.ops.constraint.copy_to_selected](../Operators/constraint/copy_to_selected.md) | Copy constraint to other selected objects/bones |
| [bpy.ops.constraint.delete](../Operators/constraint/delete.md) | Remove constraint from constraint stack |
| [bpy.ops.constraint.disable_keep_transform](../Operators/constraint/disable_keep_transform.md) | Set the influence of this constraint to zero while trying to maintain the object's transformation. Other active constraints can still influence the final transformation |
| [bpy.ops.constraint.followpath_path_animate](../Operators/constraint/followpath_path_animate.md) | Add default animation for path used by constraint if it isn't animated already |
| [bpy.ops.constraint.limitdistance_reset](../Operators/constraint/limitdistance_reset.md) | Reset limiting distance for Limit Distance Constraint |
| [bpy.ops.constraint.move_down](../Operators/constraint/move_down.md) | Move constraint down in constraint stack |
| [bpy.ops.constraint.move_to_index](../Operators/constraint/move_to_index.md) | Change the constraint's position in the list so it evaluates after the set number of others |
| [bpy.ops.constraint.move_up](../Operators/constraint/move_up.md) | Move constraint up in constraint stack |
| [bpy.ops.constraint.normalize_target_weights](../Operators/constraint/normalize_target_weights.md) | Normalize weights of all target bones |
| [bpy.ops.constraint.objectsolver_clear_inverse](../Operators/constraint/objectsolver_clear_inverse.md) | Clear inverse correction for Object Solver constraint |
| [bpy.ops.constraint.objectsolver_set_inverse](../Operators/constraint/objectsolver_set_inverse.md) | Set inverse correction for Object Solver constraint |
| [bpy.ops.constraint.remove_target](../Operators/constraint/remove_target.md) | Remove the target from the constraint |
| [bpy.ops.constraint.stretchto_reset](../Operators/constraint/stretchto_reset.md) | Reset original length of bone for Stretch To Constraint |
