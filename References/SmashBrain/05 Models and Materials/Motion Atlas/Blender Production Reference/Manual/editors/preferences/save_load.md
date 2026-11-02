---
title: "Save & Load"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/preferences/save_load.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/save_load.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/save_load.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `prefs-save-load`. ^rst-ec56cc01de94552a

# Save & Load

Section anchor. ^rst-063dc70de17aa485

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_preferences_section_save-load.webp).
Preferences Save/Load section.

## Blend Files

Section anchor. ^rst-5c42fd7ffa76506d

Reference anchor: `bpy.types.PreferencesView.use_save_prompt`. ^rst-2c5eed3e77bc0394

**Save -- Save Prompt**
Asks for confirmation before closing or opening a new blend-file
if the current file has unsaved changes.

Reference anchor: `bpy.types.PreferencesFilePaths.save_modified_images`. ^rst-bedd474226d93316

**Save Modified Images**
Controls how modified images are handled when saving the blend-file.

This affects images edited within Blender, such as painted textures,
generated images, Render Results, and Compositor Viewer node results
that have unsaved changes.

**:Ask Every Time:**
Displays a confirmation dialog when saving the blend-file, allowing
modified images to be saved individually.
**:Always Save:**
Automatically saves all modified images when saving the blend-file.
**:Never Save:**
Never saves modified images automatically when saving the blend-file.

Unsaved image changes remain in memory until they are manually saved or discarded.

**Warning**
Failing to manually save modified images will result in the changes being lost.

Render Result images and Compositor Viewer node results are temporary
and will be lost when rendering again, loading a new blend-file,
or closing Blender unless manually saved.

See [Saving Modified Images](../../files/media/image_formats.md#^rst-270af0d814b1288d).

Reference anchor: `bpy.types.PreferencesFilePaths.save_version`. ^rst-413d2df527adf6bc

**Save Versions**
Number of versions created (for backup) when saving newer versions of a file.

This option keeps saved versions of your file in the same directory,
using extensions: `.blend1`, `.blend2`, etc.,
with the number increasing to the number of versions you specify.

Older files will be named with a higher number.
E.g. with the default setting of 2, you will have three versions of your file:

  - `*.blend` -- last saved.
  - `*.blend1` -- second last saved.
  - `*.blend2` -- third last saved.

Reference anchor: `bpy.types.PreferencesFilePaths.recent_files`. ^rst-7b9fd204995ddaea

**Recent Files**
Number of files displayed in **File → Open Recent**.

Reference anchor: `bpy.types.PreferencesFilePaths.use_auto_save_temporary_files`. ^rst-177c14f1244330ac

**Auto Save**
Enables Blender's [Auto Save](../../files/blend/open_save.md#^rst-368183f021d86a43) feature,
which periodically saves a temporary backup of the current file to the [temp-dir](../../advanced/blender_directory_layout.md#^rst-9b4f84683b24b892).

This is useful for recovering work after a crash or unexpected shutdown.

Reference anchor: `bpy.types.PreferencesFilePaths.auto_save_time`. ^rst-3449ac8601a4cb4f

**Timer (Minutes)**
Specifies the interval, in minutes, between automatic saves.
Shorter intervals provide better protection but may increase disk writes slightly,
which could cause performance issues for larger files.

Reference anchor: `bpy.types.PreferencesFilePaths.file_preview_type`. ^rst-8b95a3d29b8831ee

**File Preview Types**
Select how blend-file preview are generated.
These previews are used both in the [File Browser](../file_browser.md)
and for previews shown in the operating system's file browser.

- :None: Do not generate any blend-file previews.
**:Auto:**
If there is no camera in the 3D Viewport a preview using a screenshot of the active Workspace is generated.
If a camera is in the scene, a preview of the viewport from the camera view is used.
- :Screenshot: Generate a preview by taking a screenshot of the active Workspace.
- :Camera View: Generate a preview of a Workbench render from the camera's point of view.

Reference anchor: `bpy.types.PreferencesFilePaths.use_relative_paths`. ^rst-43d7391978ddb8a2

**Default To -- Relative Paths**
Default value for [Relative Paths](../../files/blend/open_save.md#^rst-8b56efee114c5ecc) when loading external files
such as images, sounds, and linked libraries. It will be ignored if a path is already set.

Reference anchor: `bpy.types.PreferencesFilePaths.use_file_compression`. ^rst-a03522466f0b3c31

**Default To -- Compress File**
Default value for [Compress file](../../files/blend/open_save.md#^rst-7d54ac101142ed65) when saving blend-files.

Reference anchor: `bpy.types.PreferencesFilePaths.use_load_ui`. ^rst-371040bd10274d08

**Default To -- Load UI**
Default value for [Load UI](../../files/blend/open_save.md#^rst-7886f2cf16dfa641) when loading blend-files.

Reference anchor: `bpy.types.PreferencesFilePaths.use_tabs_as_spaces`. ^rst-038664e5f43863e7

**Text Files -- Tabs as Spaces**
Sets the default indentation mode for new Text Editor data-blocks.
When enabled, pressing **Tab** inserts spaces instead of a tab character.
Individual text files can override this default in the Text Editor sidebar
under **Properties → Indentation**.

Reference anchor: `bpy.ops.preferences.autoexec_path`. ^rst-543f574acd31abb8

Reference anchor: `bpy.types.PreferencesFilePaths.use_scripts_auto_execute`. ^rst-9e4523784c26ff4c

### Auto Run Python Scripts

Section anchor. ^rst-125c6413577121fd

Python scripts (including driver expressions) are not executed by default for security reasons.
You may be working on projects where you only load files from trusted sources,
making it more convenient to allow scripts to be executed automatically.

Reference anchor: `bpy.types.PathCompare`. ^rst-c2685ab81e1538c4

**Excluded Paths**
Blend-files in these folders will *not* automatically run Python scripts.
This can be used to define where blend-files from untrusted sources are kept.

**See also**
[Python Security](../../advanced/scripting/security.md).
## File Browser

Section anchor. ^rst-2cff004e542784c6

Reference anchor: `bpy.types.PreferencesFilePaths.show_recent_locations`. ^rst-605f175658d4a12e

**Show Locations -- Recent**
Hide the *Recent* panel of the [File Browser](../file_browser.md)
which displays recently accessed folders.

Reference anchor: `bpy.types.PreferencesFilePaths.show_system_bookmarks`. ^rst-c395e9d3156e5267

**Show Locations -- System**
Hide System Bookmarks in the *File Browser*.

Reference anchor: `bpy.types.PreferencesFilePaths.use_filter_files`. ^rst-2f36ae17513b961b

**Defaults -- Filter Files**
By activating this, the file region in the File Browser will only show appropriate files
(i.e. blend-files when loading a complete Blender setting).
The selection of file types may be changed in the file region.

Reference anchor: `bpy.types.PreferencesFilePaths.show_hidden_files_datablocks`. ^rst-aec1558ad96e8f89

**Defaults -- Show Hidden Files/Data-Blocks**
Display files and data-blocks whose names start with `.` in File Browsers.

By default, dot-prefixed data-block names are hidden to prevent accidental use
of internal or helper data-blocks. See [data-system-datablock-name-hidden](../../files/data_blocks.md#^rst-7ad532813bca1a87)
for more information about this naming convention.

**See also**
Hidden data-blocks can also be shown in [Data-Block Menus](../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a)
by enabling [bpy.types.Preferences.show_hidden_ids](interface.md#^rst-ee656256738b8f14).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/save_load.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/preferences/save_load.html)
