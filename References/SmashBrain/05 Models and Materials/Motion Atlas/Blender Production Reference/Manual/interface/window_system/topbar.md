---
title: "Topbar"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/window_system/topbar.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/window_system/topbar.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/window_system/topbar.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Topbar

Section anchor. ^rst-ab6e0d23ab962ec2

## Menus

Section anchor. ^rst-6ba21461a53d9149

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_window-system_topbar_menus.png).
Reference anchor: `topbar-blender_menu`. ^rst-b35785e0311e464d

### Blender Menu

Section anchor. ^rst-1be6bdba3b4af3bb

**Splash Screen**
Open the [splash](splash.md#^rst-31d58043e5d08e03).

Reference anchor: `bpy.ops.wm.splash_about`. ^rst-2d98302362d4f0a7

**About Blender**
Opens a menu displaying the following information about Blender:

  - **Version**: The Blender version.
  - **Date**: Date when Blender was compiled.
  - **Hash**: The Git Hash of the build.
This can be useful to give to support personnel when diagnosing a problem.
  - **Branch**: Optional branch name.
  - **Windowing Environment**: On Linux, this will show either Wayland or X11 depending
on the windowing environment that Blender is running on.

  - **Donate**: Open Blender's [Development Fund ](https://fund.blender.org/) website.
  - **What's New**: Open the latest release notes.
  - **Credits**: Open the [credits ](https://www.blender.org/about/credits/) webpage.
  - **License**: Open the [license ](https://www.blender.org/about/license/) webpage.
  - **Blender Store**: Open the [Blender Store ](https://store.blender.org/) website.
  - **Blender Website**: Open main [Blender ](https://www.blender.org/) website.

**Install Application Template**
Install a new [application template](../../advanced/app_templates.md#^rst-22911d5f3fb17f9f).

### File Menu

Section anchor. ^rst-b901db8f67cc390f

The options to manage files are:

**New **Ctrl-N****
Clears the current scene and loads the selected application template.
**Open **Ctrl-O****
[Open](../../files/blend/open_save.md#^rst-6a6080db99fa1f71) a blend-file.
**Open Recent **Shift-Ctrl-O****
Displays a list of the most [recently opened](../../files/blend/open_save.md#^rst-08c31d7f84b02cc2) blend-files.
Hovering over items will show a preview, and information about the blend-file.
Select any of the file names in the list to open that blend-file.

**Clear Recent Files List**
Removes items from the recent files list.
**Revert**
Reopens the current file to its last saved version.
**Recover**
Options to recover a blend-file from the accidentally closing Blender or a crash. See:

  - [bpy.ops.wm.recover_last_session](../../files/blend/open_save.md#^rst-9513c5aead82f843)
  - [bpy.ops.wm.recover_auto_save](../../files/blend/open_save.md#^rst-368183f021d86a43)

-----

**Save **Ctrl-S****
[Save](../../files/blend/open_save.md#^rst-5d601f442e7263af) the current blend-file.
**Save As... **Shift-Ctrl-S****
Opens the File Browser to specify file name and location of [save](../../files/blend/open_save.md#^rst-5d601f442e7263af).
**Save Copy...**
[Saves](../../files/blend/open_save.md#^rst-5d601f442e7263af) a copy of the current file.
**Save Incremental **Ctrl-Alt-S****
Save the current Blender file with a numerically
incremented name that does not overwrite any existing files.

----

**Link...**
Links data from an external blend-file (library) to the current one.
The editing of that data is only possible in the external library.
*Link* and *Append* are used to load in only selected parts from another file.
See [Linked Libraries](../../files/linked_libraries/index.md).
**Append...**
Appends data from an external blend-file to the current one.
The new data is copied from the external file, and completely unlinked from it.
**Data Previews**
Tools for managing [data-block previews](../../files/blend/previews.md).

-----

**Import**
Blender can use information stored in a variety of other format files which are created by
other graphics programs. See [Import/Export](../../files/import_export/index.md).
**Export**
Normally you save your work in a blend-file,
but you can export some or all of your work to a format that can be processed by other graphics programs.
See [Import/Export](../../files/import_export/index.md).

Reference anchor: `bpy.ops.wm.collection_export_all`. ^rst-e182b42b6c1aaa2a

**Export All Collections**
Invokes all [configured exporters](../../scene_layout/collections/collections.md#^rst-2a395accbb6b7403) for all collection.

-----

**External Data**
External data, like texture images and other resources,
can be stored inside the blend-file (packed) or as separate files (unpacked).
Blender keeps track of all unpacked resources via a relative or absolute path.
See [pack or unpack external data](../../files/blend/packed_data.md#^rst-7273a3e12e2cff40).

**Automatically Pack Resources**
Pack all currently used external files into the blend-file and automatically pack any files
that are added later. Unchecking this option will only stop the automatic packing for new files;
it won't unpack existing ones.
**Pack Resources**
Pack all used external files into the blend-file. After running this operator and saving the
blend-file, the external files will no longer be used -- any changes in them will no longer be
reflected in the blend-file, and you are free to move or delete them.
**Unpack Resources**
Export previously packed files back to external ones. You can choose whether to reuse existing
external files or overwrite them.
**Pack Linked Libraries**
Pack data-blocks that are [linked](../../files/linked_libraries/link_append.md) from an external
blend-file into the current one.
**Unpack Linked Libraries**
Export previously packed data-blocks back to external blend-files. Existing blend-files are
overwritten.
**Make Paths Relative**
Make all paths to external files [relative](../../files/blend/open_save.md#^rst-8b56efee114c5ecc) to the current blend-file.
**Make Paths Absolute**
Make all paths to external files absolute (= full path from the system's root).
**Report Missing Files**
This option is useful to check if there are links to unpacked files that no longer exist.
After selecting this option, a warning message will appear in the Info editor's header.
If no warning is shown, there are no missing external files.
**Find Missing Files**
In case you have broken links in a blend-file, this can help you to fix the problem.
A File Browser will show up. Select the desired directory (or a file within that directory),
and a search will be performed in it, recursively in all contained directories.
Every missing file found in the search will be recovered.
Those recoveries will be done as absolute paths,
so if you want to have relative paths you will need to select *Make Paths Relative*.

**Note**
Recovered files might need to be reloaded. You can do that one by one, or
you can save the blend-file and reload it again, so that all external files are reloaded at once.

**Clean Up**
**Purge Unused Data**
Opens a dialog to remove unused data-blocks from both the current blend-file or any
[Linked Data](../../files/linked_libraries/link_append.md) (cannot be undone).
See the [Outliner](../../editors/outliner/interface.md#^rst-7101a5a2b1609713) for more information.

Reference anchor: `bpy.ops.outliner.orphans_manage`. ^rst-a5d6a1d5ec5c6acf

**Manage Unused Data**
Opens a pop-up window of the [Outliner](../../editors/outliner/index.md) in
[Unused Data mode](../../editors/outliner/interface.md#^rst-8a5a5901ee0111d4) which lists
[data-blocks](../../files/data_blocks.md) and other data that are unused
and/or will be lost when the file is reloaded. It includes data-blocks which have only a fake user.
You can add/remove the Fake User by clicking on cross/tick icon on the right side of the Outliner.

-----

Reference anchor: `startup-file`. ^rst-54b716729db89484

**Defaults**
This menu manages the startup file which is used to store the default scene,
workspace, and interface displayed when creating a new file.

Initially this contains the [startup scene](../../editors/3dview/startup_scene.md) included with Blender.
This can be replaced by your own customized setup.

Reference anchor: `bpy.ops.wm.save_homefile`. ^rst-bd9ef43e8f9afa24

**Save Startup File**
Saves the current blend-file as the startup file.

Reference anchor: `bpy.ops.wm.read_factory_settings`. ^rst-bfa3c545044d78d6

**Load Factory Settings**
Restores the default startup file and preferences.

When an [Application Templates](../../advanced/app_templates.md) is in use the following operators are shown:

**Load Factory Blender Settings**
Loads the default settings to the original Blender settings without
the changes made from the current application template.
**Load Factory (Application Template Name) Settings**
Loads the default settings to the original application template.

**See also: [prefs-menu](../../editors/preferences/introduction.md#^rst-8f79ccaac77ba7e3).**
-----

**Quit **Ctrl-Q****
Closes Blender. The current scene is saved to a file called "quit.blend" in Blender's temporary directory
(which can be found on the "File Paths" tab of the [Preferences](../../editors/preferences/file_paths.md)).

### Edit Menu

Section anchor. ^rst-60340686af923575

**Undo, Redo, Undo History**
See [Undo & Redo](../undo_redo.md).
**Adjust Last Operation, Repeat Last, Repeat History**
See [Undo & Redo](../undo_redo.md).
**Menu Search**
Find a menu based on its name.
**Operator Search**
Execute an operator based on its name ([Developer Extras](../../editors/preferences/interface.md#^rst-2b58ff2e7ebff4e9) only).
**Rename Active Item**
Rename the active object or node;
see [Rename tool](../../files/blend/rename.md#^rst-05bee83636b3374d) for more information.
**Batch Rename**
Renames multiple data types at once;
see [Batch Rename tool](../../files/blend/rename.md#^rst-2f125ba98d6ea264) for more information.

Reference anchor: `bpy.types.ToolSettings.lock_object_mode`. ^rst-33e31e7ea2846b68

**Lock Object Modes**
Prevents selecting objects that are in a different mode than the current one.

**Note**
This option can prevent accidental mode changes, such as when you're
trying to select a bone in Pose Mode to animate it, but instead
click a piece of background scenery (which would normally select that
piece and switch to Object Mode).

You may want to disable *Lock Object Modes* for example when weighting rigged objects
or sculpting/painting where you intentionally want to switch between objects in different modes.

**Preferences **Ctrl-Comma****
Open the [Preferences window](../../editors/preferences/index.md).

Reference anchor: `topbar-render`. ^rst-b284079b2d793669

### Render Menu

Section anchor. ^rst-35cb03fa7eaba18f

**Render Image **F12****
Render the active scene at the current frame.
**Render Animation **Ctrl-F12****
Render the animation of the active scene.

**See also**
- [Rendering Animations](../../render/output/animation.md) for details.
**Render Sequencer Image **Alt-F12****
If a [Sequencer Scene](../../video_editing/sequencer_scene.md) exists that differs from the active scene, render that
scene instead.
**Render Sequencer Animation **Ctrl-Alt-F12****
Render the animation of the [Sequencer Scene](../../video_editing/sequencer_scene.md).

**Note**
Both of the sequencer render options automatically set the
[Show Sequencer Scene](../../editors/image/introduction.md#^rst-255671ec022fcfb3) toggle in the image editor Render
Result after rendering.

**Render Audio**
Mix the scene's audio to a sound file.

**See also**
- [Rendering audio](../../render/output/audio/introduction.md) for details.
**View Render **F11****
Show the Render window. (Press again to switch back to the main Blender window.)

Reference anchor: `topbar-render-view_animation`. ^rst-f01c16c8814ce2cc

**View Animation **Ctrl-F11****
Playback rendered animation in a separate player.

**See also**
- [Animation player](../../render/output/animation_player.md#^rst-343d3268b5621d1c) for details.
- [Preferences](../../editors/preferences/file_paths.md#^rst-0832a3bff284c27e) for selecting a
different animation player than the default one.
**Lock Interface**
Lock interface during rendering in favor of giving more memory to the renderer.

Reference anchor: `topbar-window`. ^rst-091fe1f169c8eca4

### Window Menu

Section anchor. ^rst-b4b773a4e1340789

**New Window**
Create a new window by copying the current window.
**New Main Window**
Create a new window with its own workspace and scene selection.
**Toggle Window Fullscreen**
Toggle the current window fullscreen.
**Next Workspace**
Switch to the next workspace.
**Previous Workspace**
Switch to the previous workspace.

Reference anchor: `bpy.types.Screen.show_statusbar`. ^rst-18450b6a9dabbd22

**Show Status Bar**
Choose whether the [Status Bar](status_bar.md)
at the bottom of the window should be displayed.

Reference anchor: `bpy.ops.screen.screenshot`. ^rst-436a99da2c01c1c9

**Save Screenshot**
Capture a picture of the current Blender window.
A File Browser will open to choose where the screenshot is saved.

Reference anchor: `bpy.ops.screen.screenshot_area`. ^rst-3709539e197eff04

**Save Screenshot (Editor)**
Capture a picture of the selected Editor.
Select the Editor by clicking **LMB** within its area after running the operator.
A File Browser will open to choose where the screenshot is saved.

### Help Menu

Section anchor. ^rst-b150bb0c925307a4

See [help-menu](../../getting_started/help.md#^rst-d319fe65dbabca13).

## Workspaces

Section anchor. ^rst-a12e432a215d53f3

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_window-system_topbar_workspaces.png).
> Figure option: :align: center
This set of tabs is used to switch between [Workspaces](workspaces.md),
which are essentially predefined window layouts.

## Scenes & Layers

Section anchor. ^rst-541ddc70761c65b0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_window-system_topbar_scenes-layers.png).
> Figure option: :align: center
These [data-block menus](../controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a) are used to select
the current [Scene](../../scene_layout/scene/index.md) and [View Layer](../../render/layers/index.md).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/window_system/topbar.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/window_system/topbar.html)
