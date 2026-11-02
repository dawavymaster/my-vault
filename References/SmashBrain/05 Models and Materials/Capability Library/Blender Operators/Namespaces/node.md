---
title: "Blender operators — node"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# node operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.node.add_collection](../Operators/node/add_collection.md) | Add a collection info node to the current node editor |
| [bpy.ops.node.add_color](../Operators/node/add_color.md) | Add a color node to the current node editor |
| [bpy.ops.node.add_file](../Operators/node/add_file.md) | Add a file node to the current node editor |
| [bpy.ops.node.add_foreach_geometry_element_zone](../Operators/node/add_foreach_geometry_element_zone.md) | Add a For Each Geometry Element zone that allows executing nodes e.g. for each vertex separately |
| [bpy.ops.node.add_group](../Operators/node/add_group.md) | Add an existing node group to the current node editor |
| [bpy.ops.node.add_group_asset](../Operators/node/add_group_asset.md) | Add a node group asset to the active node tree |
| [bpy.ops.node.add_mask](../Operators/node/add_mask.md) | Add a mask node to the current node editor |
| [bpy.ops.node.add_material](../Operators/node/add_material.md) | Add a material node to the current node editor |
| [bpy.ops.node.add_node](../Operators/node/add_node.md) | Add a node to the active tree |
| [bpy.ops.node.add_object](../Operators/node/add_object.md) | Add an object info node to the current node editor |
| [bpy.ops.node.add_repeat_zone](../Operators/node/add_repeat_zone.md) | Add a repeat zone that allows executing nodes a dynamic number of times |
| [bpy.ops.node.add_reroute](../Operators/node/add_reroute.md) | Add a reroute node |
| [bpy.ops.node.add_simulation_zone](../Operators/node/add_simulation_zone.md) | Add simulation zone input and output nodes to the active tree |
| [bpy.ops.node.attach](../Operators/node/attach.md) | Attach active node to a frame |
| [bpy.ops.node.backimage_fit](../Operators/node/backimage_fit.md) | Fit the background image to the view |
| [bpy.ops.node.backimage_sample](../Operators/node/backimage_sample.md) | Use mouse to sample background image |
| [bpy.ops.node.backimage_zoom](../Operators/node/backimage_zoom.md) | Zoom in/out the background image |
| [bpy.ops.node.bake_node_item_add](../Operators/node/bake_node_item_add.md) | Add item below active item |
| [bpy.ops.node.capture_attribute_item_add](../Operators/node/capture_attribute_item_add.md) | Add item below active item |
| [bpy.ops.node.clear_viewer_border](../Operators/node/clear_viewer_border.md) | Clear the boundaries for viewer operations |
| [bpy.ops.node.clipboard_copy](../Operators/node/clipboard_copy.md) | Copy the selected nodes to the internal clipboard |
| [bpy.ops.node.clipboard_paste](../Operators/node/clipboard_paste.md) | Paste nodes from the internal clipboard to the active node tree |
| [bpy.ops.node.collapse_hide_unused_toggle](../Operators/node/collapse_hide_unused_toggle.md) | Toggle collapsed nodes and hide unused sockets |
| [bpy.ops.node.connect_to_output](../Operators/node/connect_to_output.md) | Connect active node to the active output node of the node tree |
| [bpy.ops.node.cryptomatte_layer_add](../Operators/node/cryptomatte_layer_add.md) | Add a new input layer to a Cryptomatte node |
| [bpy.ops.node.cryptomatte_layer_remove](../Operators/node/cryptomatte_layer_remove.md) | Remove layer from a Cryptomatte node |
| [bpy.ops.node.deactivate_viewer](../Operators/node/deactivate_viewer.md) | Deactivate selected viewer node in geometry nodes |
| [bpy.ops.node.default_group_width_set](../Operators/node/default_group_width_set.md) | Set the width based on the parent group node in the current context |
| [bpy.ops.node.delete_reconnect](../Operators/node/delete_reconnect.md) | Remove nodes and reconnect nodes as if deletion was muted |
| [bpy.ops.node.detach](../Operators/node/detach.md) | Detach selected nodes from parents |
| [bpy.ops.node.detach_translate_attach](../Operators/node/detach_translate_attach.md) | Detach nodes, move and attach to frame |
| [bpy.ops.node.duplicate](../Operators/node/duplicate.md) | Duplicate selected nodes |
| [bpy.ops.node.duplicate_move](../Operators/node/duplicate_move.md) | Duplicate selected nodes and move them |
| [bpy.ops.node.duplicate_move_keep_inputs](../Operators/node/duplicate_move_keep_inputs.md) | Duplicate selected nodes keeping input links and move them |
| [bpy.ops.node.duplicate_move_linked](../Operators/node/duplicate_move_linked.md) | Duplicate selected nodes, but not their node trees, and move them |
| [bpy.ops.node.enum_definition_item_add](../Operators/node/enum_definition_item_add.md) | Add item below active item |
| [bpy.ops.node.find_node](../Operators/node/find_node.md) | Search for a node by name and focus and select it |
| [bpy.ops.node.foreach_geometry_element_zone_generation_item_add](../Operators/node/foreach_geometry_element_zone_generation_item_add.md) | Add item below active item |
| [bpy.ops.node.foreach_geometry_element_zone_input_item_add](../Operators/node/foreach_geometry_element_zone_input_item_add.md) | Add item below active item |
| [bpy.ops.node.foreach_geometry_element_zone_main_item_add](../Operators/node/foreach_geometry_element_zone_main_item_add.md) | Add item below active item |
| [bpy.ops.node.gltf_settings_node_operator](../Operators/node/gltf_settings_node_operator.md) | Add a node to the active tree for glTF export |
| [bpy.ops.node.group_insert](../Operators/node/group_insert.md) | Insert selected nodes into a node group |
| [bpy.ops.node.group_make](../Operators/node/group_make.md) | Make group from selected nodes |
| [bpy.ops.node.group_separate](../Operators/node/group_separate.md) | Separate selected nodes from the node group |
| [bpy.ops.node.hide_socket_toggle](../Operators/node/hide_socket_toggle.md) | Toggle unused node socket display |
| [bpy.ops.node.hide_toggle](../Operators/node/hide_toggle.md) | Toggle hiding of selected nodes |
| [bpy.ops.node.index_switch_item_remove](../Operators/node/index_switch_item_remove.md) | Remove an item from the index switch |
| [bpy.ops.node.insert_offset](../Operators/node/insert_offset.md) | Automatically offset nodes on insertion |
| [bpy.ops.node.interface_item_duplicate](../Operators/node/interface_item_duplicate.md) | Add a copy of the active item to the interface |
| [bpy.ops.node.interface_item_new](../Operators/node/interface_item_new.md) | Add a new item to the interface |
| [bpy.ops.node.interface_item_remove](../Operators/node/interface_item_remove.md) | Remove active item from the interface |
| [bpy.ops.node.join](../Operators/node/join.md) | Attach selected nodes to a new common frame |
| [bpy.ops.node.link](../Operators/node/link.md) | Use the mouse to create a link between two nodes |
| [bpy.ops.node.link_make](../Operators/node/link_make.md) | Make a link between selected output and input sockets |
| [bpy.ops.node.link_viewer](../Operators/node/link_viewer.md) | Link to viewer node |
| [bpy.ops.node.links_cut](../Operators/node/links_cut.md) | Use the mouse to cut (remove) some links |
| [bpy.ops.node.links_detach](../Operators/node/links_detach.md) | Remove all links to selected nodes, and try to connect neighbor nodes together |
| [bpy.ops.node.links_mute](../Operators/node/links_mute.md) | Use the mouse to mute links |
| [bpy.ops.node.move_detach_links](../Operators/node/move_detach_links.md) | Move a node to detach links |
| [bpy.ops.node.move_detach_links_release](../Operators/node/move_detach_links_release.md) | Move a node to detach links |
| [bpy.ops.node.mute_toggle](../Operators/node/mute_toggle.md) | Toggle muting of selected nodes |
| [bpy.ops.node.new_geometry_node_group_assign](../Operators/node/new_geometry_node_group_assign.md) | Create a new geometry node group and assign it to the active modifier |
| [bpy.ops.node.new_geometry_node_group_tool](../Operators/node/new_geometry_node_group_tool.md) | Create a new geometry node group for a tool |
| [bpy.ops.node.new_geometry_nodes_modifier](../Operators/node/new_geometry_nodes_modifier.md) | Create a new modifier with a new geometry node group |
| [bpy.ops.node.new_node_tree](../Operators/node/new_node_tree.md) | Create a new node tree |
| [bpy.ops.node.node_color_preset_add](../Operators/node/node_color_preset_add.md) | Add or remove a Node Color Preset |
| [bpy.ops.node.node_copy_color](../Operators/node/node_copy_color.md) | Copy color to all selected nodes |
| [bpy.ops.node.options_toggle](../Operators/node/options_toggle.md) | Toggle option buttons display for selected nodes |
| [bpy.ops.node.output_file_add_socket](../Operators/node/output_file_add_socket.md) | Add a new input to a file output node |
| [bpy.ops.node.output_file_move_active_socket](../Operators/node/output_file_move_active_socket.md) | Move the active input of a file output node up or down the list |
| [bpy.ops.node.output_file_remove_active_socket](../Operators/node/output_file_remove_active_socket.md) | Remove the active input from a file output node |
| [bpy.ops.node.preview_toggle](../Operators/node/preview_toggle.md) | Toggle preview display for selected nodes |
| [bpy.ops.node.read_viewlayers](../Operators/node/read_viewlayers.md) | Read all render layers of all used scenes |
| [bpy.ops.node.render_changed](../Operators/node/render_changed.md) | Render current scene, when input node's layer has been changed |
| [bpy.ops.node.repeat_zone_item_add](../Operators/node/repeat_zone_item_add.md) | Add item below active item |
| [bpy.ops.node.select](../Operators/node/select.md) | Select the node under the cursor |
| [bpy.ops.node.select_all](../Operators/node/select_all.md) | (De)select all nodes |
| [bpy.ops.node.select_box](../Operators/node/select_box.md) | Use box selection to select nodes |
| [bpy.ops.node.select_circle](../Operators/node/select_circle.md) | Use circle selection to select nodes |
| [bpy.ops.node.select_grouped](../Operators/node/select_grouped.md) | Select nodes with similar properties |
| [bpy.ops.node.select_lasso](../Operators/node/select_lasso.md) | Select nodes using lasso selection |
| [bpy.ops.node.select_link_viewer](../Operators/node/select_link_viewer.md) | Select node and link it to a viewer node |
| [bpy.ops.node.select_linked_from](../Operators/node/select_linked_from.md) | Select nodes linked from the selected ones |
| [bpy.ops.node.select_linked_to](../Operators/node/select_linked_to.md) | Select nodes linked to the selected ones |
| [bpy.ops.node.select_same_type_step](../Operators/node/select_same_type_step.md) | Activate and view same node type, step by step |
| [bpy.ops.node.shader_script_update](../Operators/node/shader_script_update.md) | Update shader script node with new sockets and options from the script |
| [bpy.ops.node.simulation_zone_item_add](../Operators/node/simulation_zone_item_add.md) | Add item below active item |
| [bpy.ops.node.translate_attach](../Operators/node/translate_attach.md) | Move nodes and attach to frame |
| [bpy.ops.node.translate_attach_remove_on_cancel](../Operators/node/translate_attach_remove_on_cancel.md) | Move nodes and attach to frame |
| [bpy.ops.node.tree_path_parent](../Operators/node/tree_path_parent.md) | Go to parent node tree |
| [bpy.ops.node.view_all](../Operators/node/view_all.md) | Resize view so you can see all nodes |
| [bpy.ops.node.view_selected](../Operators/node/view_selected.md) | Resize view so you can see selected nodes |
| [bpy.ops.node.viewer_border](../Operators/node/viewer_border.md) | Set the boundaries for viewer operations |
| [bpy.ops.node.viewer_shortcut_get](../Operators/node/viewer_shortcut_get.md) | Activate a specific compositor viewer node using 1,2,..,9 keys |
| [bpy.ops.node.viewer_shortcut_set](../Operators/node/viewer_shortcut_set.md) | Create a compositor viewer shortcut for the selected node by pressing ctrl+1,2,..9 |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.node.backimage_move` | Move node backdrop | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.bake_node_item_move` | Move active item | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.bake_node_item_remove` | Remove active item | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.capture_attribute_item_move` | Move active item | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.capture_attribute_item_remove` | Remove active item | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.delete` | Remove selected nodes | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.enum_definition_item_move` | Move active item | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.enum_definition_item_remove` | Remove active item | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.foreach_geometry_element_zone_generation_item_move` | Move active item | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.foreach_geometry_element_zone_generation_item_remove` | Remove active item | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.foreach_geometry_element_zone_input_item_move` | Move active item | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.foreach_geometry_element_zone_input_item_remove` | Remove active item | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.foreach_geometry_element_zone_main_item_move` | Move active item | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.foreach_geometry_element_zone_main_item_remove` | Remove active item | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.group_edit` | Edit node group | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.group_ungroup` | Ungroup selected nodes | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.index_switch_item_add` | Add bake item | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.parent_set` | Attach selected nodes | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.repeat_zone_item_move` | Move active item | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.repeat_zone_item_remove` | Remove active item | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.resize` | Resize a node | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.simulation_zone_item_move` | Move active item | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.node.simulation_zone_item_remove` | Remove active item | Sparse description below four words and no parameter description at least four words; namespace row only. |
