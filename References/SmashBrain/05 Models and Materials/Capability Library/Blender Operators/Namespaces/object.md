---
title: "Blender operators — object"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# object operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.object.add](../Operators/object/add.md) | Add an object to the scene |
| [bpy.ops.object.add_named](../Operators/object/add_named.md) | Add named object |
| [bpy.ops.object.align](../Operators/object/align.md) | Align objects |
| [bpy.ops.object.anim_transforms_to_deltas](../Operators/object/anim_transforms_to_deltas.md) | Convert object animation for normal transforms to delta transforms |
| [bpy.ops.object.armature_add](../Operators/object/armature_add.md) | Add an armature object to the scene |
| [bpy.ops.object.assign_property_defaults](../Operators/object/assign_property_defaults.md) | Assign the current values of custom properties as their defaults, for use as part of the rest pose state in NLA track mixing |
| [bpy.ops.object.bake](../Operators/object/bake.md) | Bake image textures of selected objects |
| [bpy.ops.object.bake_image](../Operators/object/bake_image.md) | Bake image textures of selected objects |
| [bpy.ops.object.camera_add](../Operators/object/camera_add.md) | Add a camera object to the scene |
| [bpy.ops.object.clear_override_library](../Operators/object/clear_override_library.md) | Delete the selected local overrides and relink their usages to the linked data-blocks if possible, else reset them and mark them as non editable |
| [bpy.ops.object.collection_add](../Operators/object/collection_add.md) | Add an object to a new collection |
| [bpy.ops.object.collection_external_asset_drop](../Operators/object/collection_external_asset_drop.md) | Add the dragged collection to the scene |
| [bpy.ops.object.collection_instance_add](../Operators/object/collection_instance_add.md) | Add a collection instance |
| [bpy.ops.object.collection_link](../Operators/object/collection_link.md) | Add an object to an existing collection |
| [bpy.ops.object.collection_objects_select](../Operators/object/collection_objects_select.md) | Select all objects in collection |
| [bpy.ops.object.collection_remove](../Operators/object/collection_remove.md) | Remove the active object from this collection |
| [bpy.ops.object.collection_unlink](../Operators/object/collection_unlink.md) | Unlink the collection from all objects |
| [bpy.ops.object.constraint_add](../Operators/object/constraint_add.md) | Add a constraint to the active object |
| [bpy.ops.object.constraint_add_with_targets](../Operators/object/constraint_add_with_targets.md) | Add a constraint to the active object, with target (where applicable) set to the selected objects/bones |
| [bpy.ops.object.constraints_clear](../Operators/object/constraints_clear.md) | Clear all constraints from the selected objects |
| [bpy.ops.object.constraints_copy](../Operators/object/constraints_copy.md) | Copy constraints to other selected objects |
| [bpy.ops.object.convert](../Operators/object/convert.md) | Convert selected objects to another type |
| [bpy.ops.object.correctivesmooth_bind](../Operators/object/correctivesmooth_bind.md) | Bind base pose in Corrective Smooth modifier |
| [bpy.ops.object.curves_empty_hair_add](../Operators/object/curves_empty_hair_add.md) | Add an empty curve object to the scene with the selected mesh as surface |
| [bpy.ops.object.curves_random_add](../Operators/object/curves_random_add.md) | Add a curves object with random curves to the scene |
| [bpy.ops.object.data_instance_add](../Operators/object/data_instance_add.md) | Add an object data instance |
| [bpy.ops.object.data_transfer](../Operators/object/data_transfer.md) | Transfer data layer(s) (weights, edge sharp, etc.) from active to selected meshes |
| [bpy.ops.object.datalayout_transfer](../Operators/object/datalayout_transfer.md) | Transfer layout of data layer(s) from active to selected meshes |
| [bpy.ops.object.delete](../Operators/object/delete.md) | Delete selected objects |
| [bpy.ops.object.duplicate](../Operators/object/duplicate.md) | Duplicate selected objects |
| [bpy.ops.object.duplicate_move](../Operators/object/duplicate_move.md) | Duplicate the selected objects and move them |
| [bpy.ops.object.duplicate_move_linked](../Operators/object/duplicate_move_linked.md) | Duplicate the selected objects, but not their object data, and move them |
| [bpy.ops.object.duplicates_make_real](../Operators/object/duplicates_make_real.md) | Make instanced objects attached to this object real |
| [bpy.ops.object.editmode_toggle](../Operators/object/editmode_toggle.md) | Toggle object's edit mode |
| [bpy.ops.object.effector_add](../Operators/object/effector_add.md) | Add an empty object with a physics effector to the scene |
| [bpy.ops.object.empty_add](../Operators/object/empty_add.md) | Add an empty object to the scene |
| [bpy.ops.object.empty_image_add](../Operators/object/empty_image_add.md) | Add an empty image type to scene with data |
| [bpy.ops.object.explode_refresh](../Operators/object/explode_refresh.md) | Refresh data in the Explode modifier |
| [bpy.ops.object.forcefield_toggle](../Operators/object/forcefield_toggle.md) | Toggle object's force field |
| [bpy.ops.object.geometry_node_bake_delete_single](../Operators/object/geometry_node_bake_delete_single.md) | Delete baked data of a single bake node or simulation |
| [bpy.ops.object.geometry_node_bake_pack_single](../Operators/object/geometry_node_bake_pack_single.md) | Pack baked data from disk into the .blend file |
| [bpy.ops.object.geometry_node_bake_single](../Operators/object/geometry_node_bake_single.md) | Bake a single bake node or simulation |
| [bpy.ops.object.geometry_node_bake_unpack_single](../Operators/object/geometry_node_bake_unpack_single.md) | Unpack baked data from the .blend file to disk |
| [bpy.ops.object.geometry_node_tree_copy_assign](../Operators/object/geometry_node_tree_copy_assign.md) | Copy the active geometry node group and assign it to the active modifier |
| [bpy.ops.object.geometry_nodes_input_attribute_toggle](../Operators/object/geometry_nodes_input_attribute_toggle.md) | Switch between an attribute and a single value to define the data for every element |
| [bpy.ops.object.geometry_nodes_move_to_nodes](../Operators/object/geometry_nodes_move_to_nodes.md) | Move inputs and outputs from in the modifier to a new node group |
| [bpy.ops.object.grease_pencil_add](../Operators/object/grease_pencil_add.md) | Add a Grease Pencil object to the scene |
| [bpy.ops.object.grease_pencil_dash_modifier_segment_add](../Operators/object/grease_pencil_dash_modifier_segment_add.md) | Add a segment to the dash modifier |
| [bpy.ops.object.grease_pencil_dash_modifier_segment_move](../Operators/object/grease_pencil_dash_modifier_segment_move.md) | Move the active dash segment up or down |
| [bpy.ops.object.grease_pencil_dash_modifier_segment_remove](../Operators/object/grease_pencil_dash_modifier_segment_remove.md) | Remove the active segment from the dash modifier |
| [bpy.ops.object.grease_pencil_time_modifier_segment_add](../Operators/object/grease_pencil_time_modifier_segment_add.md) | Add a segment to the time modifier |
| [bpy.ops.object.grease_pencil_time_modifier_segment_move](../Operators/object/grease_pencil_time_modifier_segment_move.md) | Move the active time segment up or down |
| [bpy.ops.object.grease_pencil_time_modifier_segment_remove](../Operators/object/grease_pencil_time_modifier_segment_remove.md) | Remove the active segment from the time modifier |
| [bpy.ops.object.hide_collection](../Operators/object/hide_collection.md) | Show only objects in collection (Shift to extend) |
| [bpy.ops.object.hide_render_clear_all](../Operators/object/hide_render_clear_all.md) | Reveal all render objects by setting the hide render flag |
| [bpy.ops.object.hide_view_clear](../Operators/object/hide_view_clear.md) | Reveal temporarily hidden objects |
| [bpy.ops.object.hide_view_set](../Operators/object/hide_view_set.md) | Temporarily hide objects from the viewport |
| [bpy.ops.object.hook_add_newob](../Operators/object/hook_add_newob.md) | Hook selected vertices to a newly created object |
| [bpy.ops.object.hook_add_selob](../Operators/object/hook_add_selob.md) | Hook selected vertices to the first selected object |
| [bpy.ops.object.hook_assign](../Operators/object/hook_assign.md) | Assign the selected vertices to a hook |
| [bpy.ops.object.hook_recenter](../Operators/object/hook_recenter.md) | Set hook center to cursor position |
| [bpy.ops.object.hook_remove](../Operators/object/hook_remove.md) | Remove a hook from the active object |
| [bpy.ops.object.hook_reset](../Operators/object/hook_reset.md) | Recalculate and clear offset transformation |
| [bpy.ops.object.hook_select](../Operators/object/hook_select.md) | Select affected vertices on mesh |
| [bpy.ops.object.instance_offset_from_cursor](../Operators/object/instance_offset_from_cursor.md) | Set offset used for collection instances based on cursor position |
| [bpy.ops.object.instance_offset_from_object](../Operators/object/instance_offset_from_object.md) | Set offset used for collection instances based on the active object position |
| [bpy.ops.object.instance_offset_to_cursor](../Operators/object/instance_offset_to_cursor.md) | Set cursor position to the offset used for collection instances |
| [bpy.ops.object.isolate_type_render](../Operators/object/isolate_type_render.md) | Hide unselected render objects of same type as active by setting the hide render flag |
| [bpy.ops.object.join](../Operators/object/join.md) | Join selected objects into active object |
| [bpy.ops.object.join_shapes](../Operators/object/join_shapes.md) | Copy the current resulting shape of another selected object to this one |
| [bpy.ops.object.join_uvs](../Operators/object/join_uvs.md) | Transfer UV Maps from active to selected objects (needs matching geometry) |
| [bpy.ops.object.laplaciandeform_bind](../Operators/object/laplaciandeform_bind.md) | Bind mesh to system in laplacian deform modifier |
| [bpy.ops.object.light_add](../Operators/object/light_add.md) | Add a light object to the scene |
| [bpy.ops.object.light_linking_blocker_collection_new](../Operators/object/light_linking_blocker_collection_new.md) | Create new light linking collection used by the active emitter |
| [bpy.ops.object.light_linking_blockers_link](../Operators/object/light_linking_blockers_link.md) | Light link selected blockers to the active emitter object |
| [bpy.ops.object.light_linking_blockers_select](../Operators/object/light_linking_blockers_select.md) | Select all objects which block light from this emitter |
| [bpy.ops.object.light_linking_receiver_collection_new](../Operators/object/light_linking_receiver_collection_new.md) | Create new light linking collection used by the active emitter |
| [bpy.ops.object.light_linking_receivers_link](../Operators/object/light_linking_receivers_link.md) | Light link selected receivers to the active emitter object |
| [bpy.ops.object.light_linking_receivers_select](../Operators/object/light_linking_receivers_select.md) | Select all objects which receive light from this emitter |
| [bpy.ops.object.light_linking_unlink_from_collection](../Operators/object/light_linking_unlink_from_collection.md) | Remove this object or collection from the light linking collection |
| [bpy.ops.object.lightprobe_add](../Operators/object/lightprobe_add.md) | Add a light probe object |
| [bpy.ops.object.lightprobe_cache_bake](../Operators/object/lightprobe_cache_bake.md) | Bake irradiance volume light cache |
| [bpy.ops.object.lightprobe_cache_free](../Operators/object/lightprobe_cache_free.md) | Delete cached indirect lighting |
| [bpy.ops.object.lineart_bake_strokes](../Operators/object/lineart_bake_strokes.md) | Bake Line Art for current Grease Pencil object |
| [bpy.ops.object.lineart_clear](../Operators/object/lineart_clear.md) | Clear all strokes in current Grease Pencil object |
| [bpy.ops.object.link_to_collection](../Operators/object/link_to_collection.md) | Link objects to a collection |
| [bpy.ops.object.location_clear](../Operators/object/location_clear.md) | Clear the object's location |
| [bpy.ops.object.make_dupli_face](../Operators/object/make_dupli_face.md) | Convert objects into instanced faces |
| [bpy.ops.object.make_links_data](../Operators/object/make_links_data.md) | Transfer data from active object to selected objects |
| [bpy.ops.object.make_links_scene](../Operators/object/make_links_scene.md) | Link selection to another scene |
| [bpy.ops.object.make_local](../Operators/object/make_local.md) | Make library linked data-blocks local to this file |
| [bpy.ops.object.make_override_library](../Operators/object/make_override_library.md) | Create a local override of the selected linked objects, and their hierarchy of dependencies |
| [bpy.ops.object.make_single_user](../Operators/object/make_single_user.md) | Make linked data local to each object |
| [bpy.ops.object.material_slot_add](../Operators/object/material_slot_add.md) | Add a new material slot |
| [bpy.ops.object.material_slot_assign](../Operators/object/material_slot_assign.md) | Assign active material slot to selection |
| [bpy.ops.object.material_slot_copy](../Operators/object/material_slot_copy.md) | Copy material to selected objects |
| [bpy.ops.object.material_slot_deselect](../Operators/object/material_slot_deselect.md) | Deselect by active material slot |
| [bpy.ops.object.material_slot_move](../Operators/object/material_slot_move.md) | Move the active material up/down in the list |
| [bpy.ops.object.material_slot_remove](../Operators/object/material_slot_remove.md) | Remove the selected material slot |
| [bpy.ops.object.material_slot_remove_unused](../Operators/object/material_slot_remove_unused.md) | Remove unused material slots |
| [bpy.ops.object.material_slot_select](../Operators/object/material_slot_select.md) | Select by active material slot |
| [bpy.ops.object.meshdeform_bind](../Operators/object/meshdeform_bind.md) | Bind mesh to cage in mesh deform modifier |
| [bpy.ops.object.metaball_add](../Operators/object/metaball_add.md) | Add an metaball object to the scene |
| [bpy.ops.object.mode_set](../Operators/object/mode_set.md) | Sets the object interaction mode |
| [bpy.ops.object.mode_set_with_submode](../Operators/object/mode_set_with_submode.md) | Sets the object interaction mode |
| [bpy.ops.object.modifier_add](../Operators/object/modifier_add.md) | Add a procedural operation/effect to the active object |
| [bpy.ops.object.modifier_add_node_group](../Operators/object/modifier_add_node_group.md) | Add a procedural operation/effect to the active object |
| [bpy.ops.object.modifier_apply](../Operators/object/modifier_apply.md) | Apply modifier and remove from the stack |
| [bpy.ops.object.modifier_apply_as_shapekey](../Operators/object/modifier_apply_as_shapekey.md) | Apply modifier as a new shape key and remove from the stack |
| [bpy.ops.object.modifier_convert](../Operators/object/modifier_convert.md) | Convert particles to a mesh object |
| [bpy.ops.object.modifier_copy](../Operators/object/modifier_copy.md) | Duplicate modifier at the same position in the stack |
| [bpy.ops.object.modifier_copy_to_selected](../Operators/object/modifier_copy_to_selected.md) | Copy the modifier from the active object to all selected objects |
| [bpy.ops.object.modifier_move_down](../Operators/object/modifier_move_down.md) | Move modifier down in the stack |
| [bpy.ops.object.modifier_move_to_index](../Operators/object/modifier_move_to_index.md) | Change the modifier's index in the stack so it evaluates after the set number of others |
| [bpy.ops.object.modifier_move_up](../Operators/object/modifier_move_up.md) | Move modifier up in the stack |
| [bpy.ops.object.modifier_remove](../Operators/object/modifier_remove.md) | Remove a modifier from the active object |
| [bpy.ops.object.modifier_set_active](../Operators/object/modifier_set_active.md) | Activate the modifier to use as the context |
| [bpy.ops.object.modifiers_clear](../Operators/object/modifiers_clear.md) | Clear all modifiers from the selected objects |
| [bpy.ops.object.modifiers_copy_to_selected](../Operators/object/modifiers_copy_to_selected.md) | Copy modifiers to other selected objects |
| [bpy.ops.object.move_to_collection](../Operators/object/move_to_collection.md) | Move objects to a collection |
| [bpy.ops.object.multires_base_apply](../Operators/object/multires_base_apply.md) | Modify the base mesh to conform to the displaced mesh |
| [bpy.ops.object.multires_external_pack](../Operators/object/multires_external_pack.md) | Pack displacements from an external file |
| [bpy.ops.object.multires_external_save](../Operators/object/multires_external_save.md) | Save displacements to an external file |
| [bpy.ops.object.multires_higher_levels_delete](../Operators/object/multires_higher_levels_delete.md) | Deletes the higher resolution mesh, potential loss of detail |
| [bpy.ops.object.multires_rebuild_subdiv](../Operators/object/multires_rebuild_subdiv.md) | Rebuilds all possible subdivisions levels to generate a lower resolution base mesh |
| [bpy.ops.object.multires_reshape](../Operators/object/multires_reshape.md) | Copy vertex coordinates from other object |
| [bpy.ops.object.multires_subdivide](../Operators/object/multires_subdivide.md) | Add a new level of subdivision |
| [bpy.ops.object.multires_unsubdivide](../Operators/object/multires_unsubdivide.md) | Rebuild a lower subdivision level of the current base mesh |
| [bpy.ops.object.ocean_bake](../Operators/object/ocean_bake.md) | Bake an image sequence of ocean data |
| [bpy.ops.object.origin_clear](../Operators/object/origin_clear.md) | Clear the object's origin |
| [bpy.ops.object.origin_set](../Operators/object/origin_set.md) | Set the object's origin, by either moving the data, or set to center of data, or use 3D cursor |
| [bpy.ops.object.parent_clear](../Operators/object/parent_clear.md) | Clear the object's parenting |
| [bpy.ops.object.parent_inverse_apply](../Operators/object/parent_inverse_apply.md) | Apply the object's parent inverse to its data |
| [bpy.ops.object.parent_no_inverse_set](../Operators/object/parent_no_inverse_set.md) | Set the object's parenting without setting the inverse parent correction |
| [bpy.ops.object.parent_set](../Operators/object/parent_set.md) | Set the object's parenting |
| [bpy.ops.object.particle_system_add](../Operators/object/particle_system_add.md) | Add a particle system |
| [bpy.ops.object.particle_system_remove](../Operators/object/particle_system_remove.md) | Remove the selected particle system |
| [bpy.ops.object.paths_calculate](../Operators/object/paths_calculate.md) | Generate motion paths for the selected objects |
| [bpy.ops.object.paths_update](../Operators/object/paths_update.md) | Recalculate motion paths for selected objects |
| [bpy.ops.object.paths_update_visible](../Operators/object/paths_update_visible.md) | Recalculate all visible motion paths for objects and poses |
| [bpy.ops.object.pointcloud_add](../Operators/object/pointcloud_add.md) | Add a point cloud object to the scene |
| [bpy.ops.object.posemode_toggle](../Operators/object/posemode_toggle.md) | Enable or disable posing/selecting bones |
| [bpy.ops.object.quadriflow_remesh](../Operators/object/quadriflow_remesh.md) | Create a new quad based mesh using the surface data of the current mesh. All data layers will be lost |
| [bpy.ops.object.quick_explode](../Operators/object/quick_explode.md) | Make selected objects explode |
| [bpy.ops.object.quick_fur](../Operators/object/quick_fur.md) | Add a fur setup to the selected objects |
| [bpy.ops.object.quick_liquid](../Operators/object/quick_liquid.md) | Make selected objects liquid |
| [bpy.ops.object.quick_smoke](../Operators/object/quick_smoke.md) | Use selected objects as smoke emitters |
| [bpy.ops.object.randomize_transform](../Operators/object/randomize_transform.md) | Randomize objects location, rotation, and scale |
| [bpy.ops.object.reset_override_library](../Operators/object/reset_override_library.md) | Reset the selected local overrides to their linked references values |
| [bpy.ops.object.rotation_clear](../Operators/object/rotation_clear.md) | Clear the object's rotation |
| [bpy.ops.object.scale_clear](../Operators/object/scale_clear.md) | Clear the object's scale |
| [bpy.ops.object.select_all](../Operators/object/select_all.md) | Change selection of all visible objects in scene |
| [bpy.ops.object.select_by_type](../Operators/object/select_by_type.md) | Select all visible objects that are of a type |
| [bpy.ops.object.select_camera](../Operators/object/select_camera.md) | Select the active camera |
| [bpy.ops.object.select_grouped](../Operators/object/select_grouped.md) | Select all visible objects grouped by various properties |
| [bpy.ops.object.select_hierarchy](../Operators/object/select_hierarchy.md) | Select object relative to the active object's position in the hierarchy |
| [bpy.ops.object.select_less](../Operators/object/select_less.md) | Deselect objects at the boundaries of parent/child relationships |
| [bpy.ops.object.select_linked](../Operators/object/select_linked.md) | Select all visible objects that are linked |
| [bpy.ops.object.select_mirror](../Operators/object/select_mirror.md) | Select the mirror objects of the selected object e.g. "L.sword" and "R.sword" |
| [bpy.ops.object.select_more](../Operators/object/select_more.md) | Select connected parent/child objects |
| [bpy.ops.object.select_pattern](../Operators/object/select_pattern.md) | Select objects matching a naming pattern |
| [bpy.ops.object.select_random](../Operators/object/select_random.md) | Select or deselect random visible objects |
| [bpy.ops.object.select_same_collection](../Operators/object/select_same_collection.md) | Select object in the same collection |
| [bpy.ops.object.shade_auto_smooth](../Operators/object/shade_auto_smooth.md) | Add modifier to automatically set the sharpness of mesh edges based on the angle between the neighboring faces |
| [bpy.ops.object.shade_flat](../Operators/object/shade_flat.md) | Render and display faces uniform, using face normals |
| [bpy.ops.object.shade_smooth](../Operators/object/shade_smooth.md) | Render and display faces smooth, using interpolated vertex normals |
| [bpy.ops.object.shade_smooth_by_angle](../Operators/object/shade_smooth_by_angle.md) | Set the sharpness of mesh edges based on the angle between the neighboring faces |
| [bpy.ops.object.shaderfx_add](../Operators/object/shaderfx_add.md) | Add a visual effect to the active object |
| [bpy.ops.object.shaderfx_copy](../Operators/object/shaderfx_copy.md) | Duplicate effect at the same position in the stack |
| [bpy.ops.object.shaderfx_move_down](../Operators/object/shaderfx_move_down.md) | Move effect down in the stack |
| [bpy.ops.object.shaderfx_move_to_index](../Operators/object/shaderfx_move_to_index.md) | Change the effect's position in the list so it evaluates after the set number of others |
| [bpy.ops.object.shaderfx_move_up](../Operators/object/shaderfx_move_up.md) | Move effect up in the stack |
| [bpy.ops.object.shaderfx_remove](../Operators/object/shaderfx_remove.md) | Remove a effect from the active Grease Pencil object |
| [bpy.ops.object.shape_key_add](../Operators/object/shape_key_add.md) | Add shape key to the object |
| [bpy.ops.object.shape_key_clear](../Operators/object/shape_key_clear.md) | Reset the weights of all shape keys to 0 or to the closest value respecting the limits |
| [bpy.ops.object.shape_key_lock](../Operators/object/shape_key_lock.md) | Change the lock state of all shape keys of active object |
| [bpy.ops.object.shape_key_mirror](../Operators/object/shape_key_mirror.md) | Mirror the current shape key along the local X axis |
| [bpy.ops.object.shape_key_move](../Operators/object/shape_key_move.md) | Move the active shape key up/down in the list |
| [bpy.ops.object.shape_key_remove](../Operators/object/shape_key_remove.md) | Remove shape key from the object |
| [bpy.ops.object.shape_key_retime](../Operators/object/shape_key_retime.md) | Resets the timing for absolute shape keys |
| [bpy.ops.object.shape_key_transfer](../Operators/object/shape_key_transfer.md) | Copy the active shape key of another selected object to this one |
| [bpy.ops.object.simulation_nodes_cache_bake](../Operators/object/simulation_nodes_cache_bake.md) | Bake simulations in geometry nodes modifiers |
| [bpy.ops.object.simulation_nodes_cache_calculate_to_frame](../Operators/object/simulation_nodes_cache_calculate_to_frame.md) | Calculate simulations in geometry nodes modifiers from the start to current frame |
| [bpy.ops.object.simulation_nodes_cache_delete](../Operators/object/simulation_nodes_cache_delete.md) | Delete cached/baked simulations in geometry nodes modifiers |
| [bpy.ops.object.skin_armature_create](../Operators/object/skin_armature_create.md) | Create an armature that parallels the skin layout |
| [bpy.ops.object.skin_loose_mark_clear](../Operators/object/skin_loose_mark_clear.md) | Mark/clear selected vertices as loose |
| [bpy.ops.object.skin_radii_equalize](../Operators/object/skin_radii_equalize.md) | Make skin radii of selected vertices equal on each axis |
| [bpy.ops.object.skin_root_mark](../Operators/object/skin_root_mark.md) | Mark selected vertices as roots |
| [bpy.ops.object.speaker_add](../Operators/object/speaker_add.md) | Add a speaker object to the scene |
| [bpy.ops.object.subdivision_set](../Operators/object/subdivision_set.md) | Sets a Subdivision Surface level (1 to 5) |
| [bpy.ops.object.surfacedeform_bind](../Operators/object/surfacedeform_bind.md) | Bind mesh to target in surface deform modifier |
| [bpy.ops.object.text_add](../Operators/object/text_add.md) | Add a text object to the scene |
| [bpy.ops.object.track_clear](../Operators/object/track_clear.md) | Clear tracking constraint or flag from object |
| [bpy.ops.object.track_set](../Operators/object/track_set.md) | Make the object track another object, using various methods/constraints |
| [bpy.ops.object.transfer_mode](../Operators/object/transfer_mode.md) | Switches the active object and assigns the same mode to a new one under the mouse cursor, leaving the active mode in the current one |
| [bpy.ops.object.transform_apply](../Operators/object/transform_apply.md) | Apply the object's transformation to its data |
| [bpy.ops.object.transform_axis_target](../Operators/object/transform_axis_target.md) | Interactively point cameras and lights to a location (Ctrl translates) |
| [bpy.ops.object.transform_to_mouse](../Operators/object/transform_to_mouse.md) | Snap selected item(s) to the mouse location |
| [bpy.ops.object.transforms_to_deltas](../Operators/object/transforms_to_deltas.md) | Convert normal object transforms to delta transforms, any existing delta transforms will be included as well |
| [bpy.ops.object.vertex_group_add](../Operators/object/vertex_group_add.md) | Add a new vertex group to the active object |
| [bpy.ops.object.vertex_group_assign](../Operators/object/vertex_group_assign.md) | Assign the selected vertices to the active vertex group |
| [bpy.ops.object.vertex_group_assign_new](../Operators/object/vertex_group_assign_new.md) | Assign the selected vertices to a new vertex group |
| [bpy.ops.object.vertex_group_clean](../Operators/object/vertex_group_clean.md) | Remove vertex group assignments which are not required |
| [bpy.ops.object.vertex_group_copy](../Operators/object/vertex_group_copy.md) | Make a copy of the active vertex group |
| [bpy.ops.object.vertex_group_copy_to_selected](../Operators/object/vertex_group_copy_to_selected.md) | Replace vertex groups of selected objects by vertex groups of active object |
| [bpy.ops.object.vertex_group_deselect](../Operators/object/vertex_group_deselect.md) | Deselect all selected vertices assigned to the active vertex group |
| [bpy.ops.object.vertex_group_invert](../Operators/object/vertex_group_invert.md) | Invert active vertex group's weights |
| [bpy.ops.object.vertex_group_levels](../Operators/object/vertex_group_levels.md) | Add some offset and multiply with some gain the weights of the active vertex group |
| [bpy.ops.object.vertex_group_limit_total](../Operators/object/vertex_group_limit_total.md) | Limit deform weights associated with a vertex to a specified number by removing lowest weights |
| [bpy.ops.object.vertex_group_lock](../Operators/object/vertex_group_lock.md) | Change the lock state of all or some vertex groups of active object |
| [bpy.ops.object.vertex_group_mirror](../Operators/object/vertex_group_mirror.md) | Mirror vertex group, flip weights and/or names, editing only selected vertices, flipping when both sides are selected otherwise copy from unselected |
| [bpy.ops.object.vertex_group_move](../Operators/object/vertex_group_move.md) | Move the active vertex group up/down in the list |
| [bpy.ops.object.vertex_group_normalize](../Operators/object/vertex_group_normalize.md) | Normalize weights of the active vertex group, so that the highest ones are now 1.0 |
| [bpy.ops.object.vertex_group_normalize_all](../Operators/object/vertex_group_normalize_all.md) | Normalize all weights of all vertex groups, so that for each vertex, the sum of all weights is 1.0 |
| [bpy.ops.object.vertex_group_quantize](../Operators/object/vertex_group_quantize.md) | Set weights to a fixed number of steps |
| [bpy.ops.object.vertex_group_remove](../Operators/object/vertex_group_remove.md) | Delete the active or all vertex groups from the active object |
| [bpy.ops.object.vertex_group_remove_from](../Operators/object/vertex_group_remove_from.md) | Remove the selected vertices from active or all vertex group(s) |
| [bpy.ops.object.vertex_group_select](../Operators/object/vertex_group_select.md) | Select all the vertices assigned to the active vertex group |
| [bpy.ops.object.vertex_group_set_active](../Operators/object/vertex_group_set_active.md) | Set the active vertex group |
| [bpy.ops.object.vertex_group_smooth](../Operators/object/vertex_group_smooth.md) | Smooth weights for selected vertices |
| [bpy.ops.object.vertex_parent_set](../Operators/object/vertex_parent_set.md) | Parent selected objects to the selected vertices |
| [bpy.ops.object.vertex_weight_copy](../Operators/object/vertex_weight_copy.md) | Copy weights from active to selected |
| [bpy.ops.object.vertex_weight_delete](../Operators/object/vertex_weight_delete.md) | Delete this weight from the vertex (disabled if vertex group is locked) |
| [bpy.ops.object.vertex_weight_normalize_active_vertex](../Operators/object/vertex_weight_normalize_active_vertex.md) | Normalize active vertex's weights |
| [bpy.ops.object.vertex_weight_paste](../Operators/object/vertex_weight_paste.md) | Copy this group's weight to other selected vertices (disabled if vertex group is locked) |
| [bpy.ops.object.vertex_weight_set_active](../Operators/object/vertex_weight_set_active.md) | Set as active vertex group |
| [bpy.ops.object.visual_transform_apply](../Operators/object/visual_transform_apply.md) | Apply the object's visual transformation to its data |
| [bpy.ops.object.volume_add](../Operators/object/volume_add.md) | Add a volume object to the scene |
| [bpy.ops.object.volume_import](../Operators/object/volume_import.md) | Import OpenVDB volume file |
| [bpy.ops.object.voxel_remesh](../Operators/object/voxel_remesh.md) | Calculates a new manifold mesh based on the volume of the current mesh. All data layers will be lost |
| [bpy.ops.object.voxel_size_edit](../Operators/object/voxel_size_edit.md) | Modify the mesh voxel size interactively used in the voxel remesher |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.object.add_modifier_menu` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.object.drop_geometry_nodes` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.object.drop_named_material` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.object.paths_clear` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.object.unlink_data` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.object.vertex_group_sort` | Sort vertex groups | Sparse description below four words and no parameter description at least four words; namespace row only. |
