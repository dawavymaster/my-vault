---
title: "File Browser"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/file_browser.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/file_browser.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/file_browser.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

**Source index terms:** Editors; File Browser
Reference anchor: `bpy.ops.file`. ^rst-bacea0d079e2de68

Reference anchor: `bpy.types.FileSelectParams`. ^rst-3dd37501bcdea295

Reference anchor: `bpy.types.SpaceFileBrowser`. ^rst-47f217949aecdf7a

# File Browser

Section anchor. ^rst-487436b6049693ee

The File Browser is used in all file-related operations. These include:

- Opening and saving blend-files.
- Browsing the content of other blend-files when appending or linking data-blocks
(see [Linked Libraries](../files/linked_libraries/index.md)).
- Importing from/exporting to other file formats.
- Updating the locations of previously imported media (images, videos, fonts...).

The most common way to use this editor is through modal operators (like opening or saving a blend-file).
The File Browser will appear in a new window, wait for you to select a file, and then close again.

You can also use the File Browser like a regular, permanently visible editor. In fact,
the predefined Video Editing [workspace](../interface/window_system/workspaces.md) uses it this way.
This lets you drag-and-drop media from the browser straight into e.g. the
[3D Viewport](3dview/introduction.md) or the
[Video Sequencer](video_sequencer/introduction.md), saving you some overhead.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_file-browser_editor.png).
The File Browser.

## Interface

Section anchor. ^rst-da431e3c5296c42d

### Main Region

Section anchor. ^rst-c8bdbb2b7cfa4079

The main region lists files, folders, or blend-file contents.
Hovering over an item will show a tooltip with extra information.

Reference anchor: `file_browser-previews`. ^rst-7b0ee4402f5db471

#### Previews

Section anchor. ^rst-d278dd9c5306a3f6

In its *Thumbnail* display mode, the File Browser supports many types of previews. These include:

- Image and video formats
- Fonts
- Blend-files
- Internal [Data-blocks](../files/data_blocks.md)

In order to get previews for data-blocks, these must first be generated.
See [Blend-Files Previews](../files/blend/previews.md).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_file-browser_previews.png).
> Figure option: :align: center
> Figure option: :width: 50%
The File Browser in *Thumbnail* mode.

### Directory Region

Section anchor. ^rst-aaead063c1e48006

Above the file list, there's a textbox showing the current folder path, along with buttons for navigating.

Reference anchor: `bpy.ops.file.previous`. ^rst-032351648f3b7a03

**Previous Folder **Backspace**, **Alt-Left**, **Ctrl-[**, **Mouse4****
Move to previous folder in navigation history.

Reference anchor: `bpy.ops.file.next`. ^rst-ec1fdeea989fa795

**Next Folder **Shift-Backspace**, **Alt-Right**, **Ctrl-]**, **Mouse5****
Move to next folder in navigation history.

Reference anchor: `bpy.ops.file.parent`. ^rst-db274f81b854088a

**Parent Directory **P**, **Alt-Up**, **Ctrl-Up****
Move up to parent directory.

Reference anchor: `bpy.ops.file.refresh`. ^rst-1d05a251e8511ced

**Refresh File List **R**, **Ctrl-R****
Refresh current folder.

Reference anchor: `bpy.ops.file.directory_new`. ^rst-29a1396cf94a5aea

**Create New Directory **Shift-Ctrl-N****
Create a new directory inside the current one.

Reference anchor: `bpy.types.FileSelectParams.directory`. ^rst-fc010aeec4fc00a4

**Directory **Ctrl-L****
The current folder path.
**Tab** will auto-complete an existing path.
If you type a nonexistent path, you will be prompted to create it.

Reference anchor: `bpy.types.FileSelectParams.filter_search`. ^rst-a6e4d5322526052a

**Search **Ctrl-F****
Filter items by name.
The wildcard `*` will match anything, e.g. [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/file_browser.rst) will match both `blender` and `blogger`.
There is always an implicit wildcard at the start and end of the search text,
so `blender` will also match `test_blender_file.blend`.
This field can also be used to filter some specific file extension (e.g. `.png` will list all PNG files).

Reference anchor: `bpy.types.FileSelectParams.display_type`. ^rst-2d7f0a7c71771d44

**Display Mode**
Control how files are displayed.

- :Vertical List: Displays files and folders in a vertical list. **Ctrl-1**
- :Horizontal List: Displays files and folders in a horizontal list. **Ctrl-2**
- :Thumbnails: Shows [previews](file_browser.md#^rst-7b0ee4402f5db471). **Ctrl-3**

#### Display Settings

Section anchor. ^rst-f92f60f9a1c86cfa

Reference anchor: `bpy.types.FileSelectParams.display_size`. ^rst-2af1aac6d69bcf67

**Size**
The size of the thumbnails.

Reference anchor: `bpy.types.FileSelectParams.recursion_level`. ^rst-431eb9cdb5d3097b

**Recursions**
The number of directory levels to show at once in a flat way.

- :None: List only the current directory's content.
- :Blend File: List the whole content of a blend-file (only available when linking or appending data-blocks).
- :One Level: List all subdirectories' content, one level of recursion.
- :Two Levels: List all subdirectories' content, two levels of recursion.
- :Three Levels: List all subdirectories' content, three levels of recursion.

**Hint**
Showing several levels of directories at once can be handy to e.g. see your whole collection of textures,
even if you have arranged them in a nice set of directories to avoid having hundreds of
files in a single place.

In the *Append/Link* case, showing the content of the whole blend-file lets you
link different types of data-blocks in a single operation.

**Warning**
The more levels you show at once, the more time it will take to list them all.

Reference anchor: `bpy.types.FileSelectParams.sort_method`. ^rst-64f2fd3c9ce4b993

**Sort By**
Sorts items by one of the four methods:

- :Name: Sort the file list alphabetically.
- :Extension: Sort the file list by extension/type.
- :Modified Date: Sort files by modification time.
- :Size: Sort files by size.

Reference anchor: `bpy.types.FileSelectParams.use_filter`. ^rst-36b1ac05d369d6da

#### Filter Settings

Section anchor. ^rst-9be288abbbef1db4

The toggle with the funnel icon controls whether filtering is enabled or not.
The dropdown button next to it shows the filtering options.

**File Types**
Filters files by categories, like folders, blend-files, images, etc.

Reference anchor: `bpy.types.FileSelectIDFilter`. ^rst-2c58fdbbea10a2f6

**Blender IDs**
When appending or linking, you can also filter by data-block categories, like scenes, animations, materials, etc.

Reference anchor: `bpy.types.FileSelectParams.show_hidden`. ^rst-9ff688c702c95b9e

**Show Hidden **H**, **Ctrl-H**, **Shift-Ctrl-Period****
Shows hidden files (starting with a `.`).

### Execution Region

Section anchor. ^rst-b54e6bcb98bb75f3

These controls are at the bottom of the editor.

Reference anchor: `bpy.types.FileSelectParams.filename`. ^rst-897e5bc3fa6c6fbe

**File Name**
Text field to edit the file name and extension. Turns red to warn you about overwriting an existing file.
**Tab** will auto-complete to existing names in the current directory.

**[icon omitted: remove]/[icon omitted: add] (Increment Number in Filename)**
Adds/increases or removes/decreases a trailing number in your file name
(used e.g. to store different versions of a file).

Reference anchor: `bpy.ops.file.cancel`. ^rst-d30b50756ec9f2d2

**Cancel **Esc****
Closes the File Browser and cancels the operation.

Reference anchor: `bpy.ops.file.execute`. ^rst-049f10051739f73a

**Confirm **Return****
Confirm the current directory and file name. You can also double-click a file or data-block
in the main region.

### Quick Access Region

Section anchor. ^rst-0ead9d57c913f3cb

The region on the left contains a few panels for quickly jumping to certain directories with a single click.

The *System* and *Recent* panels can be hidden using the [Save & Load](preferences/save_load.md#^rst-ec56cc01de94552a) preferences.

Reference anchor: `bpy.types.SpaceFileBrowser.bookmarks`. ^rst-32a5740d99b179ce

#### Bookmarks

Section anchor. ^rst-1c88e36be8a0aeec

A custom list of folders that you use often. You can use the buttons to the right of the list to add/remove/move
items.

Reference anchor: `bpy.types.SpaceFileBrowser.system_bookmarks`. ^rst-9c09f4e81d53c498

#### System

Section anchor. ^rst-0beecff00b53c3b9

Common directories such as the home directory in Linux or the "Documents" folder in Windows.

Reference anchor: `bpy.types.SpaceFileBrowser.system_folders`. ^rst-1b762209d79e5c18

#### Volumes

Section anchor. ^rst-6596fe72c5fb451b

Drives and network mounts.

Reference anchor: `bpy.types.SpaceFileBrowser.recent_folders`. ^rst-69b78b24d0e7be14

#### Recent

Section anchor. ^rst-aaa0177c8bb8d0e7

Recently accessed folders.

Reference anchor: `bpy.ops.file.reset_recent`. ^rst-356ddd271372f6b3

Clicking the [icon omitted: downarrow_hlt] button to the right reveals *Clear Recent Items* to fully clear this list.

### Operator Options Region

Section anchor. ^rst-e436c2ab75f606a1

The right region shows the options of the calling operator.
Besides the common actions listed below, many import/export add-ons will also expose their options there.

**Open, Save, Save As Blender File**
See [Opening & Saving](../files/blend/open_save.md).
**Open, Replace, Save As Image**
See [Supported Image Formats](../files/media/image_formats.md).
**Link/Append from Library**
See [Linked libraries](../files/linked_libraries/index.md).

For the common option:

**Relative Path**
See [files-blend-relative_paths](../files/blend/open_save.md#^rst-8b56efee114c5ecc).

### Header Region

Section anchor. ^rst-823698b16df339c8

The header only contains two menus, one with the standard editor *View* controls
and the other to list a few [Selecting](file_browser.md#^rst-6b32e59a7def4771) operators for the sake of discoverability.
These menus are not visible when the browser is in a modal window.

## Navigating

Section anchor. ^rst-5f22274af706a9a9

**Entering a Directory **Return****
Double-click a directory to enter it.
**Parent Directory **P****
Takes you up one level of directory.

### File Drop

Section anchor. ^rst-468185333d9f878c

You can also drag and drop a file or directory from your file manager into the Blender File Browser.
This will navigate to the item and select it.

## Selecting

Section anchor. ^rst-6b32e59a7def4771

Files and folders can be selected individually or in groups.

Click **LMB** to select a single item.
Hold **Ctrl** while clicking to add or remove individual items from the selection,
or **Shift** to select a range of items.

Reference anchor: `bpy.ops.file.select_all`. ^rst-0febae7bd8c77812

**All **A****
Selects all files and folders.

**None **Alt-A****
Deselects all files and folders.

**Invert **Ctrl-I****
Inverts the selection, selecting unselected items and deselecting selected ones.

Reference anchor: `bpy.ops.file.select_box`. ^rst-364e0f32e3a05f76

**Box Select**
Drag with **LMB** to [box select](../interface/selecting.md#^rst-f42d4cf6d347da01) multiple items.

**Note**
Multiple items can be selected in the File Browser, with the last selected item
considered the active one.

If an operation only accepts a single path, such as opening a blend-file,
only the active item's path is used. Other selected items are ignored.

### Arrow Keys

Section anchor. ^rst-597c74610254daa0

It is also possible to select/deselect files by "walking" through them using the arrow keys:

- Press an arrow key to select the next/previous file in the list and deselect all the others.
- Hold **Shift** to keep the current selection (and add to it).
- Hold **Shift-Ctrl** to invert the selection as you pass over it.

If no file is selected, the arrow key navigation selects the first or last file in the directory,
depending on the arrow direction.

## Editing

Section anchor. ^rst-54077a48b17e3e36

The following operations are available in the file list's context menu.

Reference anchor: `bpy.ops.file.external_operation`. ^rst-7ec3f384af469eaa

**External**
Use the operating system to perform an action on the file or directory.
The options listed below might not be available on all operating systems.

- :Open: Open the file.
- :Open Folder: Open the folder.
- :Edit: Edit the file.
- :New: Create a new file of this type.
- :Find File: Search for files of this type.
- :Show: Show this file.
- :Play: Play this file.
- :Browse: Browse this file.
- :Preview: Preview this file.
- :Print: Print this file.
- :Install: Install this file.
- :Run As User: Run as specific user.
- :Properties: Show OS Properties for this item.
- :Find in Folder: Search for items in this folder.
- :Command Prompt Here: Open a command prompt here.

Reference anchor: `bpy.ops.file.delete`. ^rst-51b3b7048d70f562

**Delete **Delete**, **X****
Delete the currently selected files or directories by moving them to the operating system's "trash".

Note, on Linux deleting directories requires KDE or GNOME.

Reference anchor: `bpy.ops.file.rename`. ^rst-beb2cf27f83790bf

**Rename **F2****
Change the name of the currently selected file or directory.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/file_browser.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/file_browser.html)
