---
title: "How to Create Extensions"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: advanced/extensions/getting_started.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/getting_started.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/getting_started.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `extensions-getting_started`. ^rst-a068aae099629583

**Source index terms:** Extensions
# How to Create Extensions

Section anchor. ^rst-0b5d3de239f33a09

Creating an extension takes only a few steps:

1. Open the directory containing the add-on code or theme file.
1. Add a [blender_manifest.toml ](https://docs.blender.org/manual/en/dev/advanced/extensions/getting_started.html#manifest)  file with all the required meta-data [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/getting_started.rst).
1. Use the [Blender command-line tool](../command_line/extension_arguments.md#^rst-26cf1f6384d4f36c) to build the extension .zip file.

How to publish to the [Blender Extensions Platform ](https://extensions.blender.org):

- [Install from Disk](../../editors/preferences/extensions.md#^rst-c6166be91586f4c7) to test if everything is working well.
- [Upload the .zip file ](https://extensions.blender.org/submit/) (this step requires Blender ID).

The extension will be held for [review ](https://extensions.blender.org/approval-queue/),
and published once the moderation team approves it.

## Extension files

Section anchor. ^rst-175a94a13015a897

An extension is shared as a `.zip` archive containing a manifest file and other files.
The expected files depend on the extension type.

### Add-on extension

Section anchor. ^rst-27a270ca4fb9ca34

[Add-ons](addons.md#^rst-63f39ccd19718960) need at least the manifest and an `__init__.py` file,
while more complex add-ons have a few different .py files or wheels together.

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/getting_started.rst#L36).

### Theme extension

Section anchor. ^rst-ce8f02aa1bddddc8

A theme extension only needs the manifest and the .xml theme file.

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/getting_started.rst#L49).

### Asset library extension

Section anchor. ^rst-b4f9ba076ff7ad13

An [asset library](asset_libraries.md#^rst-77929f9c3ed5321a) extension only needs the manifest,
the assets are hosted online.

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/getting_started.rst#L62).

**Note**
Extensions can optionally have all its files inside a folder (inside the archive).
This is a common behavior when saving a repository as ZIP from version-control platforms.

Reference anchor: `extensions-manifest`. ^rst-ff8533686d62e766

## Manifest

Section anchor. ^rst-f0389491a9eb86b2

A manifest is a file with all the meta-data required for an extension to be processed.
This example is a good starting point to the [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/getting_started.rst) that should be inside the `.zip`.

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/getting_started.rst#L81).

**Required values:**
- :blender_version_min: Minimum supported Blender version - use at least `4.2.0`.
- :id: Unique identifier for the extension.
- :license: List of [licenses](licenses.md#^rst-47ea74e69f2cd81f),
use [SPDX license identifier ](https://spdx.org/licenses/).
- :maintainer: Maintainer of the extension.
- :name: Complete name of the extension.
- :schema_version: Internal version of the file format - use `1.0.0`.
- :tagline: One-line short description, up to 64 characters - cannot end with punctuation.
- :type: "add-on", "asset-library", "theme".
- :version: Version of the extension - must follow [semantic versioning ](https://semver.org/).

**Optional values:**
- :blender_version_max: Blender version that the extension does not support, earlier versions are supported.
- :website: Website for the extension.
- :copyright: Some licenses require a copyright, copyrights must be "Year Name" or "Year-Year Name".
- :tags: List of tags. See the [list of available tags](tags.md#^rst-6f15d457b3f0a970).
**:platforms:**
List of supported platforms. If omitted, the extension will be available in all operating systems.
The available options are
["windows-x64", "windows-arm64", "macos-x64", "macos-arm64", "linux-x64"]
- :wheels: List of relative file-paths [Python Wheels](python_wheels.md#^rst-0bdda2d54c13d5ac).
**:permissions:**
Add-ons can list which resources they require. The available options are
*files*, *network*, *clipboard*, *camera*, *microphone*.
Each permission should be followed by an explanation (short single-sentence, up to 64 characters, with no end
punctuation).

**Required values for "asset-library":**
**:asset_library:**
Table with the `remote_url` of the library, see [Asset Libraries](asset_libraries.md#^rst-77929f9c3ed5321a).

**Optional values for "build":**
These values are only used by the [build](../command_line/extension_arguments.md#^rst-26cf1f6384d4f36c) sub-command.

**:paths:**
A list of file-paths relative to the manifest to include when building the package.

**:paths_exclude_pattern:**
A list of file-path patterns to exclude include when building the package.

The pattern matching is compatible with [gitignore ](https://git-scm.com/docs/gitignore).

Note that setting this value isn't supported when `paths` is also declared.

If the [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/getting_started.rst) table isn't declared the following default is used:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/getting_started.rst#L213).

**Reserved:**
These values **must not** be declared in a TOML and are reserved for internal use.

  - [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/getting_started.rst)

**Note**
All the values present in the manifest file must be filled
(i.e., cannot be empty, nor text `""`, nor list [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/getting_started.rst)).

If you don't want to set one of the optional values just exclude it from the manifest altogether.

## Command-line

Section anchor. ^rst-7f2125fcae8789e2

Extensions can be built, validated & installed via command-line.

### Build

Section anchor. ^rst-f9d34ef5ec5314fc

To build the package defined in the current directory use the following commands:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/getting_started.rst#L246).

See [build](../command_line/extension_arguments.md#^rst-26cf1f6384d4f36c) docs.

### Validate

Section anchor. ^rst-f8ab766574bba5d0

To validate the manifest without building the package:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/getting_started.rst#L257).

You may also validate a package without having to extract it first.

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/getting_started.rst#L263).

See [validate](../command_line/extension_arguments.md#^rst-716f1f96b8834e73) docs.

**See also**
[command_line-args-extensions](../command_line/extension_arguments.md#^rst-8a4129fc96b3c318).
### Publish

Section anchor. ^rst-eaacbda02b424e50

To automate the publishing of updates on the Extension Platform check the [CI/CD documentation ](https://developer.blender.org/docs/features/extensions/ci_cd/).

## Third party extension sites

Section anchor. ^rst-640f319f9e772c9b

If you want to host the extensions yourself, see the [extensions-create_repo-index](creating_repository/index.md#^rst-3dec74a1f96c3ec1) docs.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/getting_started.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/advanced/extensions/getting_started.html)
