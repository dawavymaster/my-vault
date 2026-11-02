---
title: "Blender operators — preferences"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# preferences operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.preferences.addon_disable](../Operators/preferences/addon_disable.md) | Turn off this add-on |
| [bpy.ops.preferences.addon_enable](../Operators/preferences/addon_enable.md) | Turn on this add-on |
| [bpy.ops.preferences.addon_expand](../Operators/preferences/addon_expand.md) | Display information and preferences for this add-on |
| [bpy.ops.preferences.addon_install](../Operators/preferences/addon_install.md) | Install an add-on |
| [bpy.ops.preferences.addon_refresh](../Operators/preferences/addon_refresh.md) | Scan add-on directories for new modules |
| [bpy.ops.preferences.addon_remove](../Operators/preferences/addon_remove.md) | Delete the add-on from the file system |
| [bpy.ops.preferences.addon_show](../Operators/preferences/addon_show.md) | Show add-on preferences |
| [bpy.ops.preferences.app_template_install](../Operators/preferences/app_template_install.md) | Install an application template |
| [bpy.ops.preferences.asset_library_add](../Operators/preferences/asset_library_add.md) | Add a directory to be used by the Asset Browser as source of assets |
| [bpy.ops.preferences.asset_library_remove](../Operators/preferences/asset_library_remove.md) | Remove a path to a .blend file, so the Asset Browser will not attempt to show it anymore |
| [bpy.ops.preferences.associate_blend](../Operators/preferences/associate_blend.md) | Use this installation for .blend files and to display thumbnails |
| [bpy.ops.preferences.autoexec_path_add](../Operators/preferences/autoexec_path_add.md) | Add path to exclude from auto-execution |
| [bpy.ops.preferences.autoexec_path_remove](../Operators/preferences/autoexec_path_remove.md) | Remove path to exclude from auto-execution |
| [bpy.ops.preferences.copy_prev](../Operators/preferences/copy_prev.md) | Copy settings from previous version |
| [bpy.ops.preferences.extension_repo_add](../Operators/preferences/extension_repo_add.md) | Add a new repository used to store extensions |
| [bpy.ops.preferences.extension_repo_remove](../Operators/preferences/extension_repo_remove.md) | Remove an extension repository |
| [bpy.ops.preferences.extension_url_drop](../Operators/preferences/extension_url_drop.md) | Handle dropping an extension URL |
| [bpy.ops.preferences.keyconfig_export](../Operators/preferences/keyconfig_export.md) | Export key configuration to a Python script |
| [bpy.ops.preferences.keyconfig_import](../Operators/preferences/keyconfig_import.md) | Import key configuration from a Python script |
| [bpy.ops.preferences.keyconfig_test](../Operators/preferences/keyconfig_test.md) | Test key configuration for conflicts |
| [bpy.ops.preferences.keyitem_add](../Operators/preferences/keyitem_add.md) | Add key map item |
| [bpy.ops.preferences.keyitem_remove](../Operators/preferences/keyitem_remove.md) | Remove key map item |
| [bpy.ops.preferences.keyitem_restore](../Operators/preferences/keyitem_restore.md) | Restore key map item |
| [bpy.ops.preferences.keymap_restore](../Operators/preferences/keymap_restore.md) | Restore key map(s) |
| [bpy.ops.preferences.reset_default_theme](../Operators/preferences/reset_default_theme.md) | Reset to the default theme colors |
| [bpy.ops.preferences.studiolight_copy_settings](../Operators/preferences/studiolight_copy_settings.md) | Copy Studio Light settings to the Studio Light editor |
| [bpy.ops.preferences.studiolight_install](../Operators/preferences/studiolight_install.md) | Install a user defined light |
| [bpy.ops.preferences.studiolight_new](../Operators/preferences/studiolight_new.md) | Save custom studio light from the studio light editor settings |
| [bpy.ops.preferences.theme_install](../Operators/preferences/theme_install.md) | Load and apply a Blender XML theme file |
| [bpy.ops.preferences.unassociate_blend](../Operators/preferences/unassociate_blend.md) | Remove this installation's associations with .blend files |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.preferences.keyconfig_activate` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.preferences.keyconfig_remove` | Remove key config | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.preferences.script_directory_add` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.preferences.script_directory_remove` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.preferences.studiolight_uninstall` | Delete Studio Light | Sparse description below four words and no parameter description at least four words; namespace row only. |
