---
title: "Blender's Directory Layout"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: advanced/blender_directory_layout.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

Reference anchor: `blender-directory-layout`. ^rst-cfd169f1b9771b9c

# Blender's Directory Layout

Section anchor. ^rst-0ef647d8ddd87434

This page documents the different directories used by Blender.

This can be helpful for troubleshooting, automation and customization.

## User Directories

Section anchor. ^rst-1c34de151dccaaba

User directories store preferences, startup file, installed extensions,
presets and more. By default these use the standard configuration folders
for each operating system.

### Linux

Section anchor. ^rst-366cf4873593c6bf

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst#L22).

If the `$XDG_CONFIG_HOME` environment variable is set:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst#L26).

### macOS

Section anchor. ^rst-0cbe17f94fd696fd

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst#L31).

### Windows

Section anchor. ^rst-50993dc23f084d47

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst#L36).

Reference anchor: `portable-installation`. ^rst-907c9ca54ffe8391

### Portable Installation

Section anchor. ^rst-c51f17402aa0e3e1

When running Blender from a portable drive, it's possible to keep the configuration
files on the same drive to take with you.

To enable this, create a folder named `portable` at the following locations:

- Windows: Next to the Blender executable, in the unzipped folder
- Linux: Next to the Blender executable, in the unzipped folder
- macOS: Inside the application bundle at [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)

This folder will then store preferences, startup file, installed extensions
and presets.

### Environment Variables

Section anchor. ^rst-08c0a2b2c06a43b3

The `BLENDER_USER_RESOURCES` [environment variable](command_line/arguments.md#^rst-4711bc2326feead5)
can be set to a custom directory to replace the default user directory.

## System Directories

Section anchor. ^rst-b58fa4d1ba361d21

System directories store files that come bundled with Blender and
are required for it to function. This includes scripts, presets, essential
assets and more.

### Linux

Section anchor. ^rst-6a56df0e3e40b9b7

Archive downloaded from blender.org:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst#L73).

Linux distribution packages:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst#L77).

### macOS

Section anchor. ^rst-95e50f18b66c7b8c

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst#L82).

### Windows

Section anchor. ^rst-f3e11a8d4bbb54dc

Zip file downloaded from blender.org:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst#L89).

Installer downloaded from blender.org:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst#L93).

Microsoft Store installation:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst#L97).

### Environment Variables

Section anchor. ^rst-01d00804efda3f6a

`BLENDER_SYSTEM_SCRIPTS` and `BLENDER_SYSTEM_EXTENSIONS`
[environment variables](command_line/arguments.md#^rst-4711bc2326feead5)
can be used to [bundle additional scripts and extensions](deploying_blender.md#^rst-4f72be26a657147f),
that are not part of the regular Blender installation.

Other `BLENDER_SYSTEM` environment variables can override other system paths,
though are not commonly used in practice.

Reference anchor: `blender-directory-path-layout`. ^rst-c5d25f2d3adbe206

## Path Layout

Section anchor. ^rst-8559a3acb37a0727

**`./autosave`**
Autosave blend-file location. (Windows only, temp directory used for other systems.)

Located in user directories.

**`./config`**
User configuration and session info.

Located in user directories.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)**
Blend file to load on startup.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)**
User preferences.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)**
File Browser bookmarks.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)**
Recent file menu list.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)**
Startup file for an application template.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)**
User preferences file for an application template.

**`./datafiles`**
Data files loaded at runtime.

Located in both user and system directories. User data files either override
or add to system data files.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)**
Default OpenColorIO configuration.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)**
User interface fonts.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)**
Studio light images for 3D viewport.

**`./extensions`**
Extension repositories.

Located in both user and system directories. Repositories are loaded from
both directories.

**`./scripts`**
Add-ons, presets, templates, user interface, startup scripts.

Located in both user and system directories. Scripts are loaded from
both directories.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)**
Python add-ons which may be enabled in the Preferences include import/export format support,
render engine integration and many handy utilities.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)**
Modules for add-ons to use
(added to Python's `sys.path`).

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)**
The add-ons directory which is used for bundled add-ons.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)**
Modules for `addons_core` to use (added to Python's `sys.path` when it found).

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)**
Python modules containing our core API and utility functions for other scripts to import
(added to Python's `sys.path`).

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)**
Scripts which are automatically imported on startup.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)**
Application templates installed in user directories.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)**
Application templates automatically loaded from system directories.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)**
Presets used for storing user-defined settings for cloth, render formats, etc.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)**
Example scripts which can be accessed from **Text Editor → Templates → Python**.

**[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)**
Example OSL shaders which can be accessed from
**Text Editor → Templates → Open Shading Language**.

**`./python`**
Bundled Python distribution.

Located in system directories.

Reference anchor: `local-cache-dir`. ^rst-b175bf411514da62

## Local Cache Directory

Section anchor. ^rst-8525880e0b9d9732

The cache directory is used to store persistent caches locally. Currently it is only used for the indexing of
[Asset Libraries](../files/asset_libraries/introduction.md#^rst-da544a4e72758b28). The operating system is not expected to clear this automatically.

The following path will be used:

- :Linux: [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst) if `$XDG_CACHE_HOME` is set, otherwise [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)
- :macOS: [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst)
- :Windows: `%USERPROFILE%\AppData\Local\Blender Foundation\Blender\Cache\`

Reference anchor: `temp-dir`. ^rst-9b4f84683b24b892

## Temporary Directory

Section anchor. ^rst-424904a63f845006

The temporary directory is used to store various files at run-time
(including render layers, physics cache, copy-paste buffer and crash logs).

The temporary directory is selected based on the following priority:

- User Preference (see [prefs-file-paths](../editors/preferences/file_paths.md#^rst-313f6e7a23479742)).
- Environment variables (`TEMP` on Windows, `TMP` & `TMP_DIR` on other platforms).
- The `/tmp/` directory.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/blender_directory_layout.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/advanced/blender_directory_layout.html)
