---
title: "Blender operators — particle"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# particle operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.particle.brush_edit](../Operators/particle/brush_edit.md) | Apply a stroke of brush to the particles |
| [bpy.ops.particle.connect_hair](../Operators/particle/connect_hair.md) | Connect hair to the emitter mesh |
| [bpy.ops.particle.copy_particle_systems](../Operators/particle/copy_particle_systems.md) | Copy particle systems from the active object to selected objects |
| [bpy.ops.particle.delete](../Operators/particle/delete.md) | Delete selected particles or keys |
| [bpy.ops.particle.disconnect_hair](../Operators/particle/disconnect_hair.md) | Disconnect hair from the emitter mesh |
| [bpy.ops.particle.duplicate_particle_system](../Operators/particle/duplicate_particle_system.md) | Duplicate particle system within the active object |
| [bpy.ops.particle.dupliob_copy](../Operators/particle/dupliob_copy.md) | Duplicate the current instance object |
| [bpy.ops.particle.dupliob_move_down](../Operators/particle/dupliob_move_down.md) | Move instance object down in the list |
| [bpy.ops.particle.dupliob_move_up](../Operators/particle/dupliob_move_up.md) | Move instance object up in the list |
| [bpy.ops.particle.dupliob_refresh](../Operators/particle/dupliob_refresh.md) | Refresh list of instance objects and their weights |
| [bpy.ops.particle.dupliob_remove](../Operators/particle/dupliob_remove.md) | Remove the selected instance object |
| [bpy.ops.particle.edited_clear](../Operators/particle/edited_clear.md) | Undo all edition performed on the particle system |
| [bpy.ops.particle.hair_dynamics_preset_add](../Operators/particle/hair_dynamics_preset_add.md) | Add or remove a Hair Dynamics Preset |
| [bpy.ops.particle.hide](../Operators/particle/hide.md) | Hide selected particles |
| [bpy.ops.particle.mirror](../Operators/particle/mirror.md) | Duplicate and mirror the selected particles along the local X axis |
| [bpy.ops.particle.new](../Operators/particle/new.md) | Add new particle settings |
| [bpy.ops.particle.new_target](../Operators/particle/new_target.md) | Add a new particle target |
| [bpy.ops.particle.particle_edit_toggle](../Operators/particle/particle_edit_toggle.md) | Toggle particle edit mode |
| [bpy.ops.particle.rekey](../Operators/particle/rekey.md) | Change the number of keys of selected particles (root and tip keys included) |
| [bpy.ops.particle.remove_doubles](../Operators/particle/remove_doubles.md) | Remove selected particles close enough of others |
| [bpy.ops.particle.select_all](../Operators/particle/select_all.md) | (De)select all particles' keys |
| [bpy.ops.particle.select_less](../Operators/particle/select_less.md) | Deselect boundary selected keys of each particle |
| [bpy.ops.particle.select_linked](../Operators/particle/select_linked.md) | Select all keys linked to already selected ones |
| [bpy.ops.particle.select_linked_pick](../Operators/particle/select_linked_pick.md) | Select nearest particle from mouse pointer |
| [bpy.ops.particle.select_more](../Operators/particle/select_more.md) | Select keys linked to boundary selected keys of each particle |
| [bpy.ops.particle.select_random](../Operators/particle/select_random.md) | Select a randomly distributed set of hair or points |
| [bpy.ops.particle.select_roots](../Operators/particle/select_roots.md) | Select roots of all visible particles |
| [bpy.ops.particle.select_tips](../Operators/particle/select_tips.md) | Select tips of all visible particles |
| [bpy.ops.particle.shape_cut](../Operators/particle/shape_cut.md) | Cut hair to conform to the set shape object |
| [bpy.ops.particle.subdivide](../Operators/particle/subdivide.md) | Subdivide selected particles segments (adds keys) |
| [bpy.ops.particle.target_move_down](../Operators/particle/target_move_down.md) | Move particle target down in the list |
| [bpy.ops.particle.target_move_up](../Operators/particle/target_move_up.md) | Move particle target up in the list |
| [bpy.ops.particle.target_remove](../Operators/particle/target_remove.md) | Remove the selected particle target |
| [bpy.ops.particle.unify_length](../Operators/particle/unify_length.md) | Make selected hair the same length |
| [bpy.ops.particle.weight_set](../Operators/particle/weight_set.md) | Set the weight of selected keys |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.particle.reveal` | Show hidden particles | Sparse description below four words and no parameter description at least four words; namespace row only. |
