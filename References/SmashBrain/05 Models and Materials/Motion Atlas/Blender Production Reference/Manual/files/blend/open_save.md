---
title: "Opening & Saving"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/blend/open_save.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/blend/open_save.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/blend/open_save.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Opening & Saving

Section anchor. ^rst-d22963cdf57d3f95

Opening and saving blend-files is usually done using the [File Browser](../../editors/file_browser.md).

**Tip**
Blend-files can also be opened by dragging and dropping blend-files into the Blender window.
This method also allows to [link/append](../linked_libraries/index.md) the file.

**Note: Unsaved Changes**
By default, when exiting Blender or loading a new blend-file, if you have unsaved changes,
a pop-up will ask you to either confirm discarding those changes, or save them.

This behavior can be disabled with the *Save Prompt* option in the [prefs-save-load](../../editors/preferences/save_load.md#^rst-ec56cc01de94552a) section
of the *Preferences*.

Reference anchor: `bpy.ops.wm.open_mainfile`. ^rst-6a6080db99fa1f71

## Opening Files

Section anchor. ^rst-097352e855e6b585

**UI reference**
:Menu:      **File → Open...**
:Shortcut:  **Ctrl-O**
The upper text field displays the current directory path,
and the lower text field contains the selected filename.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/files_blend_open-save_file-browser-open.png).
The File Browser in open configuration.

### Options

Section anchor. ^rst-747656c84dfb1c6d

Reference anchor: `file-load-ui`. ^rst-7886f2cf16dfa641

**Load UI**
When enabled, the screen layout saved inside each blend-file is used,
replacing the current layout and [Workspaces](../../interface/window_system/workspaces.md).
Otherwise the file screen layout is ignored.

**Tip**
If you want to work on a blend-file using your own defaults, start a fresh Blender,
open the File Browser and turn off the *Load UI* button, and open the desired file.

**Trusted Source**
When enabled, Python scripts and drivers that may be included in the file will be run automatically.
Enable this only if you created the file yourself,
or you trust that the person who gave it to you did not include any malicious code with it.
See [Python Security](../../advanced/scripting/security.md) to configure default trust options.

Reference anchor: `other-file-open-options`. ^rst-08c31d7f84b02cc2

## Open Recent

Section anchor. ^rst-04a2499b7e80b059

**UI reference**
:Menu:      **File → Open Recent**
:Shortcut:  **Shift-Ctrl-O**
Displays a list of recently opened blend-files.
Hovering over items will show a preview, and information about the blend-file.
Select any of the file names in the list to open that blend-file.
When **RMB** on a listed item, a context menu will appear; One of the available options is *Open File Location*,
which will open that location in an OS file explorer or Finder window.

Reference anchor: `bpy.ops.wm.clear_recent_files`. ^rst-18204857ab05692b

### Clear Recent Files List

Section anchor. ^rst-ec63dbead9e90ad7

Removes items from the recent files list.

**Remove**
Choose which type of items to remove.

- :All Items: Removes all recent files.
- :Items Not Found: Removes files from the list that cannot be found i.e. that have been moved or deleted.

## Recover

Section anchor. ^rst-b8f42bf3574bd733

Reference anchor: `bpy.ops.wm.recover_last_session`. ^rst-9513c5aead82f843

### Last Session

Section anchor. ^rst-e33cf9fbe6ba49c5

**UI reference**
:Menu:      **File → Recover → Last Session**
This will load the `quit.blend` file Blender automatically saved just before exiting.
This option enables you to recover your last work [Session](../../glossary/index.md#^rst-81eb0d372066d4b0) if, for example, you closed
Blender by accident.

Reference anchor: `bpy.ops.wm.recover_auto_save`. ^rst-368183f021d86a43

### Auto Save

Section anchor. ^rst-3224c60dee03b76c

**UI reference**
:Menu: **File → Recover → Auto Save**
The *Auto Save* option allows you to recover the most recent automatically saved version of your file.
This is useful in the event of a crash or if you closed Blender without saving.

Selecting this option opens a file browser pointed to your system's [temp-dir](../../advanced/blender_directory_layout.md#^rst-9b4f84683b24b892).
Auto-saved files typically have a name such as `<filename>_autosave.blend` or a random identifier,
and use the `.blend` extension.

You can configure the autosave interval and behavior in the
[Auto Save Preferences](../../editors/preferences/save_load.md#^rst-177c14f1244330ac).

**Warning**
Auto save has some limitations, notably it will not save changes in Sculpt, Texture Paint, and Edit mode.

**Important**
Only one auto-saved file is kept per project.
When recovering from an auto save, any changes made after the last save will be lost.
Older auto saves are not retained.

Reference anchor: `bpy.ops.wm.save_mainfile`. ^rst-5d601f442e7263af

## Saving Files

Section anchor. ^rst-402e695816cfa702

**UI reference**
:Menu:      **File → Save**
:Shortcut:  **Ctrl-S**
Saves the current blend-file.

If the blend-file has not been saved before, Blender automatically opens
the [Save As](open_save.md#^rst-9654da31086f6b86) file browser.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/files_blend_open-save_file-browser-save.png).
The File Browser in save configuration.

When saving a blend-file, Blender may also save modified external images
depending on the [Save Modified Images](../../editors/preferences/save_load.md#^rst-bedd474226d93316)
preference. See [Saving Modified Images](../media/image_formats.md#^rst-270af0d814b1288d).

## Save Incremental

Section anchor. ^rst-ddb6ba39fe7801a3

**UI reference**
:Menu:      **File → Save Incremental**
:Shortcut:  **Ctrl-Alt-S**
Save the current Blender file with a numerically
incremented name that does not overwrite any existing files.

Reference anchor: `bpy.ops.wm.save_as_mainfile`. ^rst-9654da31086f6b86

## Save As

Section anchor. ^rst-b2ec8d74f7c87023

**UI reference**
:Menu:      **File → Save As...**
:Shortcut:  **Shift-Ctrl-S**
Choose a file path to save the blend-file to.

**Warning**
If a file with the same given name already exists,
the text field will turn red as a warning that the file will be overwritten.

**Tip**
Use the *plus* or *minus* buttons to the right of the file name,
or **NumpadPlus**, **NumpadMinus** to increase/decrease a number at the end of the file name
(e.g. changing `file_01.blend` to `file_02.blend`).

### Options

Section anchor. ^rst-a0dad4b2174311e8

Reference anchor: `files-blend-compress`. ^rst-7d54ac101142ed65

**Compress**
Reduces the file size of the resulting blend-file but takes longer to save and load.
This option is useful for distributing files online and saving drive space for large projects.
But it can cause slowdowns when quitting Blender,
or under normal operation when auto-saving backup files.
See [files-linked_libraries-known_limitations-compression](../linked_libraries/link_append.md#^rst-a1ceb46facd47c61) for more information.

**Hint**
The used compression algorithm is Zstandard.
It is not unique to Blender so files can be compressed/decompressed with external tools.

**Versionchanged: 3.0**
Prior to this version, the compression algorithm used was Gzip.
This means to open newer blend-files in versions prior to 3.0,
blend-files must first be saved without compression in a newer version of Blender
or decompressed using an external Zstandard tool.

**Remap Relative**
This option remaps [files-blend-relative_paths](open_save.md#^rst-8b56efee114c5ecc)
(such as linked libraries and images) when saving a file in a new location.
**Save Copy**
Saves a copy of the actual working state but does not make the saved file active.

## Save Copy

Section anchor. ^rst-4226e335b6ce7f9c

**UI reference**
:Menu:      **File → Save Copy...**
Choose a file path to save the blend-file to, but return to editing the original file upon completion.
This can be used to save backups of the current working state without modifying the original file.

For options see [bpy.ops.wm.save_as_mainfile](open_save.md#^rst-9654da31086f6b86).

Reference anchor: `files-blend-relative_paths`. ^rst-8b56efee114c5ecc

## Relative Paths

Section anchor. ^rst-92dde819ed4a3df0

Many blend-files reference external images or other linked blend-files.
A path tells Blender where to look for these files.
If the external files are moved, the blend-file that references them will not look right.

When you specify one of these external files, the default option is to make the path relative.
Blender stores a partial path evaluated relative to the directory location of the referencing blend-file.
This choice helps when you need to reorganize folders or move your files.

With a relative path, you can move the blend-file to a new location provided
the externally linked files are moved along with it.
For example, you could send someone a folder that contains a blend-file
and a subfolder of external images that it references.

When relative paths are supported, the File Browser provides a *Relative Path* checkbox,
when entering the path into a text field, use a double slash prefix (`//`) to make it so.

Relative paths are the default but this can be changed
in the [File](../../editors/preferences/file_paths.md) tab of the *Preferences*.

**Note**
You cannot use relative paths into a new *untitled* blend-file.
Save it before linking to external files.

**Hint**
If it is necessary to relocate a blend-file relative to its linked resources,
use Blender's File [Save As](open_save.md#^rst-5d601f442e7263af)
function which has an option to *Remap Relative* file links.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/blend/open_save.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/blend/open_save.html)
