---
title: "File Paths"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/preferences/file_paths.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/file_paths.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/file_paths.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.PreferencesFilePaths`. ^rst-9d9f7ac6a5a04dde

Reference anchor: `prefs-file-paths`. ^rst-313f6e7a23479742

# File Paths

Section anchor. ^rst-9b5f4f1f9bda11f9

The *File* section in *Preferences* allows you to configure auto-save preferences
and set default file paths for blend-files, rendered images, and more.

Locations for various external files can be set for the following options:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_preferences_section_file-paths.webp).
Preferences File Paths section.

**Hint**
The default path `//` refers to the folder of the currently open blend-file
(see [files-blend-relative_paths](../../files/blend/open_save.md#^rst-8b56efee114c5ecc) for details).

## Data

Section anchor. ^rst-72140efe2e313f5a

Reference anchor: `bpy.types.PreferencesFilePaths.font_directory`. ^rst-2e8b030bc4b56d66

**Fonts**
Default location to browse for [text object](../../modeling/texts/index.md) font files.

Reference anchor: `bpy.types.PreferencesFilePaths.texture_directory`. ^rst-b6644bf77366d42b

**Textures**
Default location to browse for image textures.

Reference anchor: `bpy.types.PreferencesFilePaths.sound_directory`. ^rst-ad60aaef46bed9d5

**Sounds**
Default location to browse for sound files.

Reference anchor: `bpy.types.PreferencesFilePaths.temporary_directory`. ^rst-769809c214e29ece

**Temporary Files**
The directory for storing temporary save files. The path must reference an existing directory
or it will be ignored and the systems temporary directory will be used instead.
When left blank, the systems temporary directory will be used (see [temp-dir](../../advanced/blender_directory_layout.md#^rst-9b4f84683b24b892) for details).

### Render

Section anchor. ^rst-c7687e81c7d583f1

Reference anchor: `bpy.types.PreferencesFilePaths.render_output_directory`. ^rst-0f4379c8870a01cb

**Render Output**
Where rendered images/videos are saved.

Reference anchor: `bpy.types.PreferencesFilePaths.render_cache_directory`. ^rst-c9467a583af524c9

**Render Cache**
The location where cached render images are stored.

Reference anchor: `bpy.types.PreferencesFilePaths.texture_cache_directory`. ^rst-deed19cce34b7c07

**Texture Cache**
Directory to store `.tx` texture cache files, relative to the
source image file or as an absolute path.
Used by the Cycles [Texture Cache](../../render/cycles/render_settings/performance.md#^rst-0160f424f26fa947).

Reference anchor: `bpy.ops.preferences.script_directory_add`. ^rst-490814d1045c8a21

Reference anchor: `bpy.ops.preferences.script_directory_remove`. ^rst-3c4a3f6adaec26a2

Reference anchor: `bpy.types.ScriptDirectory`. ^rst-a0eb734fefc1816a

## Script Directories

Section anchor. ^rst-ce3d54ee013c2743

Additional locations to search for Python scripts.

Each path can be given a *Name* to signify to purpose of that script directory.

By default, Blender looks in several directories (platform dependent) for scripts.
By adding a user script path in the preferences an additional directory is used.
This can be used to store your own scripts and add-ons independently of the current Blender version.

You will need to create specific subfolders in this path which match the structure of the `scripts`
folder found in Blender's installation directory.

The following subdirectories will be used when present:

**`startup/`**
Modules in this folder will be imported on startup.
**`addons/`**
Legacy add-ons located here will be listed in the add-ons preferences.
**`modules/`**
Modules in this folder can be imported by other scripts.
**`presets/`**
Presets in this folder will be added to existing presets.

**Hint**
For add-ons it is now recommended to use a local extension repository if you wish
to define additional locations to install and manage them.

To make use of these you will need to define them as [extensions](../../advanced/extensions/index.md#^rst-0e839aaabd5cc88f).

**Note**
You have to restart Blender for all changes to the users scripts to take effect.

## Applications

Section anchor. ^rst-642400d6afdc657d

Reference anchor: `bpy.types.PreferencesFilePaths.image_editor`. ^rst-8b35aeb8cba3db6d

**Image Editor**
The path to an external program to use for image editing.

Reference anchor: `bpy.types.PreferencesFilePaths.animation_player_preset`. ^rst-0832a3bff284c27e

**Animation Player**
The program used for playing back rendered animations via
[View Animation](../../interface/window_system/topbar.md#^rst-f01c16c8814ce2cc).

By default this is set to *Internal* which uses Blender's built-in
[animation player](../../render/output/animation_player.md#^rst-343d3268b5621d1c).

This has the advantage that all image formats supported by Blender can be played back
and no 3rd party application needs to be installed.

Reference anchor: `prefs-file_paths-text_editor`. ^rst-abfaefe9fe8ec906

### Text Editor

Section anchor. ^rst-1ddc33182330475d

Reference anchor: `bpy.types.PreferencesFilePaths.text_editor`. ^rst-298e255a8d778c06

**Program**
Command to launch the text editor when using [Edit Externally](../text_editor.md#^rst-d3c388594a66fee3),
either a full path or a command in `$PATH`. Use the internal editor when left blank.

Reference anchor: `bpy.types.PreferencesFilePaths.text_editor_args`. ^rst-bbaaa492c2109ea8

**Arguments**
Defines the specific format of the arguments with which the text editor opens files.

The supported expansions are as follows:

  - `$filepath`: The absolute path of the file.
  - `$line`: The line to open at (Optional).
  - `$column`: The column to open from the beginning of the line (Optional).
  - `$line0` & `$column0` similar to the above but they start at zero.

Example: `-f $filepath -l $line -c $column`

## Development

Section anchor. ^rst-2416d719c8aa58c4

Only visible when [Developer Extras](interface.md#^rst-2b58ff2e7ebff4e9) are enabled.

Reference anchor: `bpy.types.PreferencesFilePaths.i18n_branches_directory`. ^rst-bd8af0797bbfda35

**I18n Branches**
The path to the `/branches` directory of your local SVN translation copy, to allow translating from the UI.

## Known Limitations

Section anchor. ^rst-476b274bb7f061f5

### Permissions on Windows

Section anchor. ^rst-40bb1e32dc70f06a

Be sure that you have the right privileges for running the executable accessing the path defined.
On Windows for instance, if the option "Run this program as an administrator" is enabled for the executable,
it will lead to a failure to open the editor due to a limitation within the OS User Account Control.
Running a program with elevated privileges is potentially dangerous!

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/file_paths.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/preferences/file_paths.html)
