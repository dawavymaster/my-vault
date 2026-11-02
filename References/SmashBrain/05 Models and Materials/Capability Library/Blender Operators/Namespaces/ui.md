---
title: "Blender operators — ui"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# ui operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.ui.assign_default_button](../Operators/ui/assign_default_button.md) | Set this property's current value as the new default |
| [bpy.ops.ui.button_string_clear](../Operators/ui/button_string_clear.md) | Unsets the text of the active button |
| [bpy.ops.ui.copy_as_driver_button](../Operators/ui/copy_as_driver_button.md) | Create a new driver with this property as input, and copy it to the internal clipboard. Use Paste Driver to add it to the target property, or Paste Driver Variables to extend an existing driver |
| [bpy.ops.ui.copy_data_path_button](../Operators/ui/copy_data_path_button.md) | Copy the RNA data path for this property to the clipboard |
| [bpy.ops.ui.copy_driver_to_selected_button](../Operators/ui/copy_driver_to_selected_button.md) | Copy the property's driver from the active item to the same property of all selected items, if the same property exists |
| [bpy.ops.ui.copy_python_command_button](../Operators/ui/copy_python_command_button.md) | Copy the Python command matching this button |
| [bpy.ops.ui.copy_to_selected_button](../Operators/ui/copy_to_selected_button.md) | Copy the property's value from the active item to the same property of all selected items if the same property exists |
| [bpy.ops.ui.drop_color](../Operators/ui/drop_color.md) | Drop colors to buttons |
| [bpy.ops.ui.drop_material](../Operators/ui/drop_material.md) | Drag material to Material slots in Properties |
| [bpy.ops.ui.drop_name](../Operators/ui/drop_name.md) | Drop name to button |
| [bpy.ops.ui.editsource](../Operators/ui/editsource.md) | Edit UI source code of the active button |
| [bpy.ops.ui.eyedropper_bone](../Operators/ui/eyedropper_bone.md) | Sample a bone from the 3D View or the Outliner to store in a property |
| [bpy.ops.ui.eyedropper_color](../Operators/ui/eyedropper_color.md) | Sample a color from the Blender window to store in a property |
| [bpy.ops.ui.eyedropper_colorramp](../Operators/ui/eyedropper_colorramp.md) | Sample a color band |
| [bpy.ops.ui.eyedropper_colorramp_point](../Operators/ui/eyedropper_colorramp_point.md) | Point-sample a color band |
| [bpy.ops.ui.eyedropper_depth](../Operators/ui/eyedropper_depth.md) | Sample depth from the 3D view |
| [bpy.ops.ui.eyedropper_driver](../Operators/ui/eyedropper_driver.md) | Pick a property to use as a driver target |
| [bpy.ops.ui.eyedropper_grease_pencil_color](../Operators/ui/eyedropper_grease_pencil_color.md) | Sample a color from the Blender Window and create Grease Pencil material |
| [bpy.ops.ui.eyedropper_id](../Operators/ui/eyedropper_id.md) | Sample a data-block from the 3D View to store in a property |
| [bpy.ops.ui.jump_to_target_button](../Operators/ui/jump_to_target_button.md) | Switch to the target object or bone |
| [bpy.ops.ui.list_start_filter](../Operators/ui/list_start_filter.md) | Start entering filter text for the list in focus |
| [bpy.ops.ui.override_idtemplate_clear](../Operators/ui/override_idtemplate_clear.md) | Delete the selected local override and relink its usages to the linked data-block if possible, else reset it and mark it as non editable |
| [bpy.ops.ui.override_idtemplate_make](../Operators/ui/override_idtemplate_make.md) | Create a local override of the selected linked data-block, and its hierarchy of dependencies |
| [bpy.ops.ui.override_idtemplate_reset](../Operators/ui/override_idtemplate_reset.md) | Reset the selected local override to its linked reference values |
| [bpy.ops.ui.override_remove_button](../Operators/ui/override_remove_button.md) | Remove an override operation |
| [bpy.ops.ui.override_type_set_button](../Operators/ui/override_type_set_button.md) | Create an override operation, or set the type of an existing one |
| [bpy.ops.ui.reloadtranslation](../Operators/ui/reloadtranslation.md) | Force a full reload of UI translation |
| [bpy.ops.ui.reset_default_button](../Operators/ui/reset_default_button.md) | Reset this property's value to its default value |
| [bpy.ops.ui.unset_property_button](../Operators/ui/unset_property_button.md) | Clear the property and use default or generated value in operators |
| [bpy.ops.ui.view_drop](../Operators/ui/view_drop.md) | Drag and drop onto a data-set or item within the data-set |
| [bpy.ops.ui.view_item_rename](../Operators/ui/view_item_rename.md) | Rename the active item in the data-set view |
| [bpy.ops.ui.view_start_filter](../Operators/ui/view_start_filter.md) | Start entering filter text for the data-set in focus |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.ui.button_execute` | Presses active button | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.ui.view_scroll` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
