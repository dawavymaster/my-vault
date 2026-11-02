---
title: "Add-ons"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/preferences/addons.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/addons.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/addons.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Add-ons

Section anchor. ^rst-e859734947073ad4

The Add-ons section lets you manage secondary scripts, called “Add-ons” that extend Blender's functionality.
Most of the time you can get add-ons as part of the [Extensions](../../advanced/extensions/index.md#^rst-0e839aaabd5cc88f) system.

In this section you can search, install, enable and disable Add-ons.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_preferences_section_addons.webp).
Blender Preferences Add-ons section.

**Tip**
If the Add-on does not activate when enabled,
check the [Console window](../../advanced/command_line/index.md#^rst-64df16bba51f5310)
for any errors that may have occurred.

## Filtering Add-ons

Section anchor. ^rst-bca38093199a9080

Reference anchor: `bpy.types.WindowManager.addon_search`. ^rst-fde291cac12febec

**Search Add-ons**
Blender comes with some preinstalled Add-ons already, ready to be enabled.
But you can also add your own, or any interesting ones you find on the web.

Reference anchor: `bpy.types.PreferencesView.show_addons_enabled_only`. ^rst-9a47ee3b9de5f0fd

**Enabled Add-ons Only**
Shows only enabled add-ons for the current Category.

**Add-on Tags**
Add-ons are assigned categories by what areas of Blender they affect.

## Add-on Settings

Section anchor. ^rst-1e24770828f28115

**Refresh Local**
Scan extension & legacy add-ons for changes to modules & meta-data (similar to restarting).
Any issues are reported as warnings.
**Install from Disk**
Install an extension from a `.zip` package.
This is installed to a Local Repository and no updates will be available.

This can also be used to install legacy Add-ons, for more information see:
[prefs-extensions-install_legacy_addon](addons.md#^rst-bf3963ad43a321b0).

Reference anchor: `bpy.ops.preferences.addon_enable`. ^rst-824b5b7bda6d6725

Reference anchor: `bpy.ops.preferences.addon_disable`. ^rst-d39145a2a9b8ee99

## Enabling & Disabling Add-ons

Section anchor. ^rst-3c62394ab24b7dc6

To enable or disable an add-on check or uncheck the box to the right of the add-ons.

The add-on functionality should be immediately available.

## Add-on Information

Section anchor. ^rst-1a30457c9e877c7e

You can click the arrow at the left of the add-on box to see more information,
such as its location, a description and a link to the documentation.
Here you can also find a button to report a bug specific of this add-on.

Reference anchor: `bpy.types.AddonPreferences`. ^rst-de7c1c7cee9edc3a

### Add-on Preferences

Section anchor. ^rst-32aea8a3c0d3540e

Some add-ons may have their own preferences which can be found
in the *Preferences* section of the add-on information box.

Some add-ons use this section for example to enable/disable
certain functions of the add-on. Sometimes these might even all default to off.
So it is important to check if the enabled add-on has any particular preferences.

Reference anchor: `prefs-extensions-install_legacy_addon`. ^rst-bf3963ad43a321b0

## Installing Legacy Add-ons

Section anchor. ^rst-c019f6f8fb692f7e

To install legacy add-ons, click the *Install from Disk* menu item and select the add-on's
`.py` file (if it has only one such file) or its `.zip` file.

The add-on will not be automatically enabled after installation; click the checkbox to do that.

**Refresh**
Scans the [Add-on Directory](../../advanced/blender_directory_layout.md#^rst-cfd169f1b9771b9c) for new add-ons.

**Tip**
While this screen doesn't allow installing a folder-based addon with loose `.py` files,
you can still do so by adding it as a [Script Directory](file_paths.md#^rst-a0eb734fefc1816a):

1. Create an empty directory in a location of your choice (e.g. `my_scripts`).
1. Add a subdirectory under `my_scripts` called `addons`
    (it *must* have this name for Blender to recognize it).
1. Place your addon folder inside this `addons` folder.
1. Open the *File Paths* section of the *Preferences*.
1. Add a *Script Directories* entry pointing to your script folder (e.g. `my_scripts`).
1. Save the preferences and restart Blender for it to recognize the new add-on location.

The add-ons in this folder will automatically become available; all you need to
do is enable them.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/addons.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/preferences/addons.html)
