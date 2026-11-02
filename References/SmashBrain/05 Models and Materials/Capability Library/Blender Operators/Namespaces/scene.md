---
title: "Blender operators — scene"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# scene operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.scene.freestyle_add_edge_marks_to_keying_set](../Operators/scene/freestyle_add_edge_marks_to_keying_set.md) | Add the data paths to the Freestyle Edge Mark property of selected edges to the active keying set |
| [bpy.ops.scene.freestyle_add_face_marks_to_keying_set](../Operators/scene/freestyle_add_face_marks_to_keying_set.md) | Add the data paths to the Freestyle Face Mark property of selected polygons to the active keying set |
| [bpy.ops.scene.freestyle_alpha_modifier_add](../Operators/scene/freestyle_alpha_modifier_add.md) | Add an alpha transparency modifier to the line style associated with the active lineset |
| [bpy.ops.scene.freestyle_color_modifier_add](../Operators/scene/freestyle_color_modifier_add.md) | Add a line color modifier to the line style associated with the active lineset |
| [bpy.ops.scene.freestyle_fill_range_by_selection](../Operators/scene/freestyle_fill_range_by_selection.md) | Fill the Range Min/Max entries by the min/max distance between selected mesh objects and the source object (either a user-specified object or the active camera) |
| [bpy.ops.scene.freestyle_geometry_modifier_add](../Operators/scene/freestyle_geometry_modifier_add.md) | Add a stroke geometry modifier to the line style associated with the active lineset |
| [bpy.ops.scene.freestyle_lineset_add](../Operators/scene/freestyle_lineset_add.md) | Add a line set into the list of line sets |
| [bpy.ops.scene.freestyle_lineset_copy](../Operators/scene/freestyle_lineset_copy.md) | Copy the active line set to the internal clipboard |
| [bpy.ops.scene.freestyle_lineset_move](../Operators/scene/freestyle_lineset_move.md) | Change the position of the active line set within the list of line sets |
| [bpy.ops.scene.freestyle_lineset_paste](../Operators/scene/freestyle_lineset_paste.md) | Paste the internal clipboard content to the active line set |
| [bpy.ops.scene.freestyle_lineset_remove](../Operators/scene/freestyle_lineset_remove.md) | Remove the active line set from the list of line sets |
| [bpy.ops.scene.freestyle_linestyle_new](../Operators/scene/freestyle_linestyle_new.md) | Create a new line style, reusable by multiple line sets |
| [bpy.ops.scene.freestyle_modifier_copy](../Operators/scene/freestyle_modifier_copy.md) | Duplicate the modifier within the list of modifiers |
| [bpy.ops.scene.freestyle_modifier_move](../Operators/scene/freestyle_modifier_move.md) | Move the modifier within the list of modifiers |
| [bpy.ops.scene.freestyle_modifier_remove](../Operators/scene/freestyle_modifier_remove.md) | Remove the modifier from the list of modifiers |
| [bpy.ops.scene.freestyle_module_add](../Operators/scene/freestyle_module_add.md) | Add a style module into the list of modules |
| [bpy.ops.scene.freestyle_module_move](../Operators/scene/freestyle_module_move.md) | Change the position of the style module within in the list of style modules |
| [bpy.ops.scene.freestyle_module_open](../Operators/scene/freestyle_module_open.md) | Open a style module file |
| [bpy.ops.scene.freestyle_module_remove](../Operators/scene/freestyle_module_remove.md) | Remove the style module from the stack |
| [bpy.ops.scene.freestyle_stroke_material_create](../Operators/scene/freestyle_stroke_material_create.md) | Create Freestyle stroke material for testing |
| [bpy.ops.scene.freestyle_thickness_modifier_add](../Operators/scene/freestyle_thickness_modifier_add.md) | Add a line thickness modifier to the line style associated with the active lineset |
| [bpy.ops.scene.gltf2_action_filter_refresh](../Operators/scene/gltf2_action_filter_refresh.md) | Refresh list of actions |
| [bpy.ops.scene.gpencil_brush_preset_add](../Operators/scene/gpencil_brush_preset_add.md) | Add or remove grease pencil brush preset |
| [bpy.ops.scene.gpencil_material_preset_add](../Operators/scene/gpencil_material_preset_add.md) | Add or remove Grease Pencil material preset |
| [bpy.ops.scene.new](../Operators/scene/new.md) | Add new scene by type |
| [bpy.ops.scene.new_sequencer](../Operators/scene/new_sequencer.md) | Add new scene by type in the sequence editor and assign to active strip |
| [bpy.ops.scene.render_view_add](../Operators/scene/render_view_add.md) | Add a render view |
| [bpy.ops.scene.render_view_remove](../Operators/scene/render_view_remove.md) | Remove the selected render view |
| [bpy.ops.scene.view_layer_add](../Operators/scene/view_layer_add.md) | Add a view layer |
| [bpy.ops.scene.view_layer_add_aov](../Operators/scene/view_layer_add_aov.md) | Add a Shader AOV |
| [bpy.ops.scene.view_layer_add_lightgroup](../Operators/scene/view_layer_add_lightgroup.md) | Add a Light Group |
| [bpy.ops.scene.view_layer_add_used_lightgroups](../Operators/scene/view_layer_add_used_lightgroups.md) | Add all used Light Groups |
| [bpy.ops.scene.view_layer_remove](../Operators/scene/view_layer_remove.md) | Remove the selected view layer |
| [bpy.ops.scene.view_layer_remove_unused_lightgroups](../Operators/scene/view_layer_remove_unused_lightgroups.md) | Remove all unused Light Groups |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.scene.delete` | Delete active scene | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.scene.view_layer_remove_aov` | Remove Active AOV | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.scene.view_layer_remove_lightgroup` | Remove Active Lightgroup | Sparse description below four words and no parameter description at least four words; namespace row only. |
