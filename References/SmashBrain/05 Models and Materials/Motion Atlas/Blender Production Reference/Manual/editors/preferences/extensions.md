---
title: "Get Extensions"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/preferences/extensions.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/extensions.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/extensions.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.Addon`. ^rst-730468b65772d326

Reference anchor: `bpy.ops.wm.addon`. ^rst-768edf8419626bbc

Reference anchor: `bpy.types.WindowManager.addon`. ^rst-b4f9a95f198911c8

Reference anchor: `bpy.ops.preferences.addon`. ^rst-803eb3f896373557

Reference anchor: `prefs-extensions`. ^rst-51e2fbccff10c4c8

Reference anchor: `bpy.ops.extensions`. ^rst-7405092ca1fa16bd

# Get Extensions

Section anchor. ^rst-738ab7f3eb166f2f

The *Get Extensions* section lets you install and manage extensions preferences.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_preferences_section_extensions.webp).
Blender Preferences Extensions section.

**See also**
To learn about extensions and how to create them, refer to the [Extensions](../../advanced/extensions/index.md#^rst-0e839aaabd5cc88f) page.

Reference anchor: `prefs-extensions-install`. ^rst-c6166be91586f4c7

## Installing Extensions

Section anchor. ^rst-7faab5fef53a5f69

There are different ways to install an extension:

**Install from the Website**
Drag the installation URL into Blender.
**Install from Blender**
Search for the extension name and click on Install.
**[Install from Disk](extensions.md#^rst-1f024e2649972a6e)**
Use the drop-down menu in the top right,
or drag-and-drop an extension `.zip` package into Blender.

**Note**
Any installed extension can be removed. This is a permanent change, though.
To stop an extension temporarily, it is better to Disable it instead.

**Hint**
See [network troubleshooting](../../troubleshooting/network.md) for issues connecting to remote repositories.

## Updating Extensions

Section anchor. ^rst-82e98dd6c6ce12dd

You need to manually check for available updates.
Once an update is found, Blender will let you update any of the available extensions.
If updates are available an *Update All* button will be available to install all available updates.

The current available version of an extension on the repository will always be considered the latest version.

## Enable/Disable

Section anchor. ^rst-d79f2c94f3ae0e00

Once an extension is installed it can be disabled (or re-enabled) as part of the user preferences.
Some extension types do not support this, and will always be shown as enabled.

**Tip**
If the Add-on does not activate when enabled,
check the [Console window](../../advanced/command_line/index.md)
for any errors that may have occurred.

## Extension Settings

Section anchor. ^rst-d2fb8621ec62d968

**Visit Extensions Platform**
Opens [extensions.blender.org ](https://extensions.blender.org/) in a web browser.

Reference anchor: `bpy.ops.extensions.repo_sync_all`. ^rst-ec0d418307a280c5

**Refresh Remote**
Manually check the online repositories for available updates.

Reference anchor: `bpy.ops.extensions.repo_refresh_all`. ^rst-f97623bd6e537d13

**Refresh Local**
Scan extension & legacy add-ons for changes to modules & meta-data
(similar to restarting). Any issues are reported as warnings.

Reference anchor: `bpy.ops.extensions.package_upgrade_all`. ^rst-f9c66d526a04f6e1

**Install Available Updates**
Update all the extensions that have an update available.

Reference anchor: `bpy.ops.extensions.package_install_files`. ^rst-1f024e2649972a6e

**Install from Disk**
Install an extension from a `.zip` package.
This is installed to a Local Repository and no updates will be available.

This can also be used to install legacy Add-ons, for more information see:
[prefs-extensions-install_legacy_addon](addons.md#^rst-bf3963ad43a321b0).

Reference anchor: `bpy.types.WindowManager.extension_type`. ^rst-917b1053bf9fc953

## Filter by Type

Section anchor. ^rst-b46fdae806972b13

Or show only extensions of a single type:

- :All: Show all extensions.
- :Add-ons: Only show add-ons.
- :Asset Libraries: Only show asset libraries.
- :Themes: Only show themes.

## Repositories

Section anchor. ^rst-dd295010d6a017ca

By default Blender has a Remote Repository pointing towards the
[Official Blender Extensions Platform ](https://extensions.blender.org) and two Local Repositories.

In the cases where more repositories are needed (e.g., to access third party extension platforms),
new repositories can be added.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editor_preferences_section_extensions_repositories.png).
> Figure option: :width: 450px
Repositories.

To add new repositories click on the **+** icon:

**Add Remote Repository**
Add a repository from a URL.
**Add Local Repository**
Add a repository which will be managed by the user (to be used with Install from Disk).

To remove repositories click on the **-** icon:

**Remove Repository**
Remove an extension repository.
**Remove Repository & Files**
Remove a repository and delete all associated files when removing.

These changes are permanent and cannot be reversed.

### Remote Repository

Section anchor. ^rst-07062ff3b361c0be

Remote repository with support for listing and updating extensions.

Options:

**Check for Updates on Startup**
Allows Blender to check for updates upon launch.
When updates are available a notification will be visible on the status bar.
**Access Token**
Personal access token, may be required by some repositories.

### Local Repository

Section anchor. ^rst-e2c0e750a1420390

A repository managed manually by the users.

There are two types of local repositories. By default new local repositories are added as User repositories.
This is what you want most of the time.

After creating a repository they can be changed in the Advanced options to have a source System.
These repositories are intended to [bundle extensions](../../advanced/deploying_blender.md#^rst-4f72be26a657147f)
with Blender, to make it portable.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/extensions.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/preferences/extensions.html)
