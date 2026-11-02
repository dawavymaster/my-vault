---
title: "Blender operators — extensions"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# extensions operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.extensions.package_disable](../Operators/extensions/package_disable.md) | Turn off this extension |
| [bpy.ops.extensions.package_enable_not_installed](../Operators/extensions/package_enable_not_installed.md) | Turn on this extension |
| [bpy.ops.extensions.package_install](../Operators/extensions/package_install.md) | Download and install the extension |
| [bpy.ops.extensions.package_install_files](../Operators/extensions/package_install_files.md) | Install extensions from files into a locally managed repository |
| [bpy.ops.extensions.package_obsolete_marked](../Operators/extensions/package_obsolete_marked.md) | Zeroes package versions, useful for development - to test upgrading |
| [bpy.ops.extensions.package_theme_disable](../Operators/extensions/package_theme_disable.md) | Turn off this theme |
| [bpy.ops.extensions.package_theme_enable](../Operators/extensions/package_theme_enable.md) | Turn off this theme |
| [bpy.ops.extensions.package_uninstall](../Operators/extensions/package_uninstall.md) | Disable and uninstall the extension |
| [bpy.ops.extensions.package_upgrade_all](../Operators/extensions/package_upgrade_all.md) | Upgrade all the extensions to their latest version for all the remote repositories |
| [bpy.ops.extensions.repo_lock_all](../Operators/extensions/repo_lock_all.md) | Lock repositories - to test locking |
| [bpy.ops.extensions.repo_refresh_all](../Operators/extensions/repo_refresh_all.md) | Scan extension & legacy add-ons for changes to modules & meta-data (similar to restarting). Any issues are reported as warnings |
| [bpy.ops.extensions.repo_sync_all](../Operators/extensions/repo_sync_all.md) | Refresh the list of extensions for all the remote repositories |
| [bpy.ops.extensions.repo_unlock](../Operators/extensions/repo_unlock.md) | Remove the repository file-system lock |
| [bpy.ops.extensions.repo_unlock_all](../Operators/extensions/repo_unlock_all.md) | Unlock repositories - to test unlocking |
| [bpy.ops.extensions.userpref_allow_online](../Operators/extensions/userpref_allow_online.md) | Allow internet access. Blender may access configured online extension repositories. Installed third party add-ons may access the internet for their own functionality |
| [bpy.ops.extensions.userpref_allow_online_popup](../Operators/extensions/userpref_allow_online_popup.md) | Allow internet access. Blender may access configured online extension repositories. Installed third party add-ons may access the internet for their own functionality |
| [bpy.ops.extensions.userpref_show_online](../Operators/extensions/userpref_show_online.md) | Show system preferences "Network" panel to allow online access |
| [bpy.ops.extensions.userpref_tags_set](../Operators/extensions/userpref_tags_set.md) | Set the value of all tags |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.extensions.dummy_progress` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.extensions.package_install_marked` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.extensions.package_mark_clear` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.extensions.package_mark_clear_all` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.extensions.package_mark_set` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.extensions.package_mark_set_all` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.extensions.package_show_clear` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.extensions.package_show_set` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.extensions.package_show_settings` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.extensions.package_uninstall_marked` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.extensions.package_uninstall_system` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.extensions.repo_enable_from_drop` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.extensions.repo_sync` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.extensions.status_clear` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.extensions.status_clear_errors` | (undocumented operator) | Operator description explicitly undocumented; retained in snapshot, no standalone card. |
| `bpy.ops.extensions.userpref_show_for_update` | Open extensions preferences | Sparse description below four words and no parameter description at least four words; namespace row only. |
