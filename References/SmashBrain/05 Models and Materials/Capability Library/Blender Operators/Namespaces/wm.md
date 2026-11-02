---
title: "Blender operators — wm"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# wm operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.wm.alembic_export](../Operators/wm/alembic_export.md) | Export current scene in an Alembic archive |
| [bpy.ops.wm.alembic_import](../Operators/wm/alembic_import.md) | Load an Alembic archive |
| [bpy.ops.wm.append](../Operators/wm/append.md) | Append from a Library .blend file |
| [bpy.ops.wm.batch_rename](../Operators/wm/batch_rename.md) | Rename multiple items at once |
| [bpy.ops.wm.blend_strings_utf8_validate](../Operators/wm/blend_strings_utf8_validate.md) | Check and fix all strings in current .blend file to be valid UTF-8 Unicode (needed for some old, 2.4x area files) |
| [bpy.ops.wm.call_asset_shelf_popover](../Operators/wm/call_asset_shelf_popover.md) | Open a predefined asset shelf in a popup |
| [bpy.ops.wm.call_menu](../Operators/wm/call_menu.md) | Open a predefined menu |
| [bpy.ops.wm.call_menu_pie](../Operators/wm/call_menu_pie.md) | Open a predefined pie menu |
| [bpy.ops.wm.call_panel](../Operators/wm/call_panel.md) | Open a predefined panel |
| [bpy.ops.wm.clear_recent_files](../Operators/wm/clear_recent_files.md) | Clear the recent files list |
| [bpy.ops.wm.collada_export](../Operators/wm/collada_export.md) | Save a Collada file |
| [bpy.ops.wm.collada_import](../Operators/wm/collada_import.md) | Load a Collada file |
| [bpy.ops.wm.collection_export_all](../Operators/wm/collection_export_all.md) | Invoke all configured exporters for all collections |
| [bpy.ops.wm.context_collection_boolean_set](../Operators/wm/context_collection_boolean_set.md) | Set boolean values for a collection of items |
| [bpy.ops.wm.context_cycle_array](../Operators/wm/context_cycle_array.md) | Set a context array value (useful for cycling the active mesh edit mode) |
| [bpy.ops.wm.context_cycle_enum](../Operators/wm/context_cycle_enum.md) | Toggle a context value |
| [bpy.ops.wm.context_cycle_int](../Operators/wm/context_cycle_int.md) | Set a context value (useful for cycling active material, shape keys, groups, etc.) |
| [bpy.ops.wm.context_modal_mouse](../Operators/wm/context_modal_mouse.md) | Adjust arbitrary values with mouse input |
| [bpy.ops.wm.context_scale_float](../Operators/wm/context_scale_float.md) | Scale a float context value |
| [bpy.ops.wm.context_scale_int](../Operators/wm/context_scale_int.md) | Scale an int context value |
| [bpy.ops.wm.context_set_boolean](../Operators/wm/context_set_boolean.md) | Set a context value |
| [bpy.ops.wm.context_set_enum](../Operators/wm/context_set_enum.md) | Set a context value |
| [bpy.ops.wm.context_set_float](../Operators/wm/context_set_float.md) | Set a context value |
| [bpy.ops.wm.context_set_id](../Operators/wm/context_set_id.md) | Set a context value to an ID data-block |
| [bpy.ops.wm.context_set_int](../Operators/wm/context_set_int.md) | Set a context value |
| [bpy.ops.wm.context_set_string](../Operators/wm/context_set_string.md) | Set a context value |
| [bpy.ops.wm.context_set_value](../Operators/wm/context_set_value.md) | Set a context value |
| [bpy.ops.wm.context_toggle](../Operators/wm/context_toggle.md) | Toggle a context value |
| [bpy.ops.wm.context_toggle_enum](../Operators/wm/context_toggle_enum.md) | Toggle a context value |
| [bpy.ops.wm.debug_menu](../Operators/wm/debug_menu.md) | Open a popup to set the debug level |
| [bpy.ops.wm.doc_view](../Operators/wm/doc_view.md) | Open online reference docs in a web browser |
| [bpy.ops.wm.doc_view_manual_ui_context](../Operators/wm/doc_view_manual_ui_context.md) | View a context based online manual in a web browser |
| [bpy.ops.wm.drop_import_file](../Operators/wm/drop_import_file.md) | Operator that allows file handlers to receive file drops |
| [bpy.ops.wm.grease_pencil_export_pdf](../Operators/wm/grease_pencil_export_pdf.md) | Export Grease Pencil to PDF |
| [bpy.ops.wm.grease_pencil_export_svg](../Operators/wm/grease_pencil_export_svg.md) | Export Grease Pencil to SVG |
| [bpy.ops.wm.grease_pencil_import_svg](../Operators/wm/grease_pencil_import_svg.md) | Import SVG into Grease Pencil |
| [bpy.ops.wm.interface_theme_preset_add](../Operators/wm/interface_theme_preset_add.md) | Add a custom theme to the preset list |
| [bpy.ops.wm.interface_theme_preset_remove](../Operators/wm/interface_theme_preset_remove.md) | Remove a custom theme from the preset list |
| [bpy.ops.wm.interface_theme_preset_save](../Operators/wm/interface_theme_preset_save.md) | Save a custom theme in the preset list |
| [bpy.ops.wm.keyconfig_preset_add](../Operators/wm/keyconfig_preset_add.md) | Add a custom keymap configuration to the preset list |
| [bpy.ops.wm.keyconfig_preset_remove](../Operators/wm/keyconfig_preset_remove.md) | Remove a custom keymap configuration from the preset list |
| [bpy.ops.wm.lib_reload](../Operators/wm/lib_reload.md) | Reload the given library |
| [bpy.ops.wm.lib_relocate](../Operators/wm/lib_relocate.md) | Relocate the given library to one or several others |
| [bpy.ops.wm.link](../Operators/wm/link.md) | Link from a Library .blend file |
| [bpy.ops.wm.memory_statistics](../Operators/wm/memory_statistics.md) | Print memory statistics to the console |
| [bpy.ops.wm.obj_export](../Operators/wm/obj_export.md) | Save the scene to a Wavefront OBJ file |
| [bpy.ops.wm.obj_import](../Operators/wm/obj_import.md) | Load a Wavefront OBJ scene |
| [bpy.ops.wm.open_mainfile](../Operators/wm/open_mainfile.md) | Open a Blender file |
| [bpy.ops.wm.operator_cheat_sheet](../Operators/wm/operator_cheat_sheet.md) | List all the operators in a text-block, useful for scripting |
| [bpy.ops.wm.operator_defaults](../Operators/wm/operator_defaults.md) | Set the active operator to its default values |
| [bpy.ops.wm.operator_preset_add](../Operators/wm/operator_preset_add.md) | Add or remove an Operator Preset |
| [bpy.ops.wm.operator_presets_cleanup](../Operators/wm/operator_presets_cleanup.md) | Remove outdated operator properties from presets that may cause problems |
| [bpy.ops.wm.owner_disable](../Operators/wm/owner_disable.md) | Disable add-on for workspace |
| [bpy.ops.wm.owner_enable](../Operators/wm/owner_enable.md) | Enable add-on for workspace |
| [bpy.ops.wm.path_open](../Operators/wm/path_open.md) | Open a path in a file browser |
| [bpy.ops.wm.ply_export](../Operators/wm/ply_export.md) | Save the scene to a PLY file |
| [bpy.ops.wm.ply_import](../Operators/wm/ply_import.md) | Import an PLY file as an object |
| [bpy.ops.wm.previews_batch_clear](../Operators/wm/previews_batch_clear.md) | Clear selected .blend file's previews |
| [bpy.ops.wm.previews_batch_generate](../Operators/wm/previews_batch_generate.md) | Generate selected .blend file's previews |
| [bpy.ops.wm.previews_clear](../Operators/wm/previews_clear.md) | Clear data-block previews (only for some types like objects, materials, textures, etc.) |
| [bpy.ops.wm.previews_ensure](../Operators/wm/previews_ensure.md) | Ensure data-block previews are available and up-to-date (to be saved in .blend file, only for some types like materials, textures, etc.) |
| [bpy.ops.wm.properties_add](../Operators/wm/properties_add.md) | Add your own property to the data-block |
| [bpy.ops.wm.properties_context_change](../Operators/wm/properties_context_change.md) | Jump to a different tab inside the properties editor |
| [bpy.ops.wm.properties_edit](../Operators/wm/properties_edit.md) | Change a custom property's type, or adjust how it is displayed in the interface |
| [bpy.ops.wm.properties_edit_value](../Operators/wm/properties_edit_value.md) | Edit the value of a custom property |
| [bpy.ops.wm.properties_remove](../Operators/wm/properties_remove.md) | Internal use (edit a property data_path) |
| [bpy.ops.wm.radial_control](../Operators/wm/radial_control.md) | Set some size property (e.g. brush size) with mouse wheel |
| [bpy.ops.wm.read_factory_settings](../Operators/wm/read_factory_settings.md) | Load factory default startup file and preferences. To make changes permanent, use "Save Startup File" and "Save Preferences" |
| [bpy.ops.wm.read_factory_userpref](../Operators/wm/read_factory_userpref.md) | Load factory default preferences. To make changes to preferences permanent, use "Save Preferences" |
| [bpy.ops.wm.read_history](../Operators/wm/read_history.md) | Reloads history and bookmarks |
| [bpy.ops.wm.read_homefile](../Operators/wm/read_homefile.md) | Open the default file |
| [bpy.ops.wm.read_userpref](../Operators/wm/read_userpref.md) | Load last saved preferences |
| [bpy.ops.wm.recover_auto_save](../Operators/wm/recover_auto_save.md) | Open an automatically saved file to recover it |
| [bpy.ops.wm.recover_last_session](../Operators/wm/recover_last_session.md) | Open the last closed file ("quit.blend") |
| [bpy.ops.wm.redraw_timer](../Operators/wm/redraw_timer.md) | Simple redraw timer to test the speed of updating the interface |
| [bpy.ops.wm.revert_mainfile](../Operators/wm/revert_mainfile.md) | Reload the saved file |
| [bpy.ops.wm.save_as_mainfile](../Operators/wm/save_as_mainfile.md) | Save the current file in the desired location |
| [bpy.ops.wm.save_homefile](../Operators/wm/save_homefile.md) | Make the current file the default startup file |
| [bpy.ops.wm.save_mainfile](../Operators/wm/save_mainfile.md) | Save the current Blender file |
| [bpy.ops.wm.save_userpref](../Operators/wm/save_userpref.md) | Make the current preferences default |
| [bpy.ops.wm.search_menu](../Operators/wm/search_menu.md) | Pop-up a search over all menus in the current context |
| [bpy.ops.wm.search_operator](../Operators/wm/search_operator.md) | Pop-up a search over all available operators in current context |
| [bpy.ops.wm.search_single_menu](../Operators/wm/search_single_menu.md) | Pop-up a search for a menu in current context |
| [bpy.ops.wm.set_stereo_3d](../Operators/wm/set_stereo_3d.md) | Toggle 3D stereo support for current window (or change the display mode) |
| [bpy.ops.wm.splash](../Operators/wm/splash.md) | Open the splash screen with release info |
| [bpy.ops.wm.splash_about](../Operators/wm/splash_about.md) | Open a window with information about Blender |
| [bpy.ops.wm.stl_export](../Operators/wm/stl_export.md) | Save the scene to an STL file |
| [bpy.ops.wm.stl_import](../Operators/wm/stl_import.md) | Import an STL file as an object |
| [bpy.ops.wm.sysinfo](../Operators/wm/sysinfo.md) | Generate system information, saved into a text file |
| [bpy.ops.wm.tool_set_by_brush_type](../Operators/wm/tool_set_by_brush_type.md) | Look up the most appropriate tool for the given brush type and activate that |
| [bpy.ops.wm.tool_set_by_id](../Operators/wm/tool_set_by_id.md) | Set the tool by name (for key-maps) |
| [bpy.ops.wm.tool_set_by_index](../Operators/wm/tool_set_by_index.md) | Set the tool by index (for key-maps) |
| [bpy.ops.wm.toolbar_prompt](../Operators/wm/toolbar_prompt.md) | Leader key like functionality for accessing tools |
| [bpy.ops.wm.url_open](../Operators/wm/url_open.md) | Open a website in the web browser |
| [bpy.ops.wm.url_open_preset](../Operators/wm/url_open_preset.md) | Open a preset website in the web browser |
| [bpy.ops.wm.usd_export](../Operators/wm/usd_export.md) | Export current scene in a USD archive |
| [bpy.ops.wm.usd_import](../Operators/wm/usd_import.md) | Import USD stage into current scene |
| [bpy.ops.wm.window_close](../Operators/wm/window_close.md) | Close the current window |
| [bpy.ops.wm.window_fullscreen_toggle](../Operators/wm/window_fullscreen_toggle.md) | Toggle the current window full-screen |
| [bpy.ops.wm.window_new](../Operators/wm/window_new.md) | Create a new window |
| [bpy.ops.wm.window_new_main](../Operators/wm/window_new_main.md) | Create a new main window with its own workspace and scene selection |
| [bpy.ops.wm.xr_navigation_fly](../Operators/wm/xr_navigation_fly.md) | Move/turn relative to the VR viewer or controller |
| [bpy.ops.wm.xr_navigation_grab](../Operators/wm/xr_navigation_grab.md) | Navigate the VR scene by grabbing with controllers |
| [bpy.ops.wm.xr_navigation_reset](../Operators/wm/xr_navigation_reset.md) | Reset VR navigation deltas relative to session base pose |
| [bpy.ops.wm.xr_navigation_teleport](../Operators/wm/xr_navigation_teleport.md) | Set VR viewer location to controller raycast hit location |
| [bpy.ops.wm.xr_session_toggle](../Operators/wm/xr_session_toggle.md) | Open a view for use with virtual reality headsets, or close it if already opened |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.wm.console_toggle` | Toggle System Console | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.wm.context_menu_enum` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.wm.context_pie_enum` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.wm.doc_view_manual` | Load online manual | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.wm.drop_blend_file` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.wm.operator_pie_enum` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.wm.quit_blender` | Quit Blender | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.wm.toolbar` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.wm.toolbar_fallback_pie` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
