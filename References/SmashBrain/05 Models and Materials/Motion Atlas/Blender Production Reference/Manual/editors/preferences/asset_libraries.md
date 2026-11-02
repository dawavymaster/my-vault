---
title: "Asset Libraries"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/preferences/asset_libraries.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/asset_libraries.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/asset_libraries.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.UserAssetLibrary`. ^rst-4441497e40475424

# Asset Libraries

Section anchor. ^rst-c28d7f1cca9dcac7

Asset Libraries define locations where Blender searches for assets.

Asset libraries can point to directories on the local file system or to
online asset repositories. Once added, assets contained in those libraries
are available in the [Asset Browser](../asset_browser.md) and other asset selectors.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_preferences_section_assets.webp).
Blender Preferences Asset Libraries section.

To create a local asset library, create an empty directory and add it to the
[ui-list-view](../../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66). Any asset contained in blend-files within that directory
or its subdirectories will automatically become available in the Asset Browser.

The library name is only used within Blender to identify the asset library
and can be changed at any time.

## Options

Section anchor. ^rst-a9237cc17d1cd679

Reference anchor: `bpy.types.UserAssetLibrary.path`. ^rst-ca037e83d798cb67

**Path**
Directory containing the asset library.

Only available for local asset libraries.

Reference anchor: `bpy.types.UserAssetLibrary.remote_url`. ^rst-045a4f8bb3a2cf51

**URL**
URL of the online asset library.

Only available for online asset libraries.

Reference anchor: `bpy.types.UserAssetLibrary.import_method`. ^rst-a487cdb087c8f418

**Import Method**
Default method used when importing assets from this library.

This setting is used unless overridden by the
[Asset Browser](../asset_browser.md#^rst-1dc18807733a0839).

This option is not available for built-in asset libraries.

**[Link](../../files/linked_libraries/link_append.md#^rst-096b86673d3d53f4)**
Links the asset into the current blend-file.

Linked assets remain read-only and continue to reference the original
asset library. Changes made to the source asset are reflected in all
files that link it.

**Note**
Linking is not supported for online asset libraries.

**[Append](../../files/linked_libraries/link_append.md#^rst-a5277b81c7a4721a)**
Creates an independent copy of the asset and all of its dependencies.

Every imported asset is appended as new data, even if the same asset
has already been imported previously.

Dependencies include any data referenced by the asset, such as meshes,
materials, node groups, objects, constraints, or drivers.

Later changes made to the original asset library are not reflected in
the appended copy.

**Pack**
Imports the asset as linked data and immediately packs it into the
current blend-file.

This creates a self-contained blend-file while preserving the behavior
of linked assets during import.

Useful when sharing files or archiving projects that should not depend
on the original asset library.

Reference anchor: `bpy.types.UserAssetLibrary.use_relative_path`. ^rst-d7dcd1765ba20a86

**Relative Path**
Stores the library location as a relative path whenever possible.

This is useful when the asset library resides alongside a project and may
be moved together with it.

Reference anchor: `essentials-library`. ^rst-9c5822bd5d74345f

## Essentials Library

Section anchor. ^rst-473c47ea838300e7

The built-in *Essentials* asset library provides assets that are included
with Blender.

Reference anchor: `bpy.types.PreferencesAssetLibraries.use_online_essentials`. ^rst-cfc2d0f7a2fc96a8

**Include Online Essentials**
Includes additional assets hosted online in the *Essentials* library.

Downloading these assets requires
[Online Access](system.md#^rst-e177e3b50a093412)
to be enabled in the Preferences.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/asset_libraries.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/preferences/asset_libraries.html)
