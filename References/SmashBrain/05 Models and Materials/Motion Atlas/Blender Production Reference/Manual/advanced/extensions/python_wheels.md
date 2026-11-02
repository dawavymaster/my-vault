---
title: "Python Wheels"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: advanced/extensions/python_wheels.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/python_wheels.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/python_wheels.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `extensions-python_wheels`. ^rst-0bdda2d54c13d5ac

# Python Wheels

Section anchor. ^rst-906e4fb6fc9cf2c7

**Todo**
- Guidelines for wheel selecting the version to use.
- Finalize a policy for how conflicting versions of a wheel are handled.

[Python wheels ](https://pythonwheels.com/) (`*.whl`) are the standard way of distributing Python modules.
They are supported in Blender to make self-contained Python [Extensions](index.md#^rst-0e839aaabd5cc88f).

## Guidelines

Section anchor. ^rst-c54ae99ea6a11b27

- By convention, always locate the files under `./wheels/`.

## Requirements

Section anchor. ^rst-86c030fbe93d527d

- Wheels must be bundled unmodified from [Python's package index ](https://pypi.org).
- Wheels must include their dependencies.
- Wheels filenames must match Python's binary distribution specification:
[see docs ](https://packaging.python.org/en/latest/specifications/binary-distribution-format/#file-name-convention).
*Wheels downloaded from Python's package index will follow this convention.*
- Use forward slashes as path separators when listing them on the
[manifest](getting_started.md#^rst-ff8533686d62e766).

## How to Bundle Wheels

Section anchor. ^rst-5efdd566a74d1a91

Python wheels  (`*.whl`) can be bundled using the following steps.

**Downloading Wheels**
Download the wheel to the directory `./wheels/`.

For wheels that are platform independent this example downloads `jsmin`:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/python_wheels.rst#L45).

For wheels that contain binary compiled files, wheels for all supported platforms should be included:

This example downloads `pillow` - the popular image manipulation module.

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/python_wheels.rst#L54).

The available platform identifiers are listed on
[pillow's download page ](https://pypi.org/project/pillow/#files).

**Update the Manifest**
In `blender_manifest.toml` include the wheels as a list of paths, e.g.

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/python_wheels.rst#L66).

Now installing the package will extract the wheel into the extensions own `site-packages` directory.

**Running**
Once the extension has been installed you can check the module is being loaded by importing it in the
Python console and printing its location:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/python_wheels.rst#L80).

## Platform Builds

Section anchor. ^rst-8ca3536772d6bccb

Wheels can severely impact the size of an extension. To mitigate this, it is possible to build different
extension zip files for each unique required platform.

For this you need to use the `--split-platforms` option from the
[build](../command_line/extension_arguments.md#^rst-26cf1f6384d4f36c) command.

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/python_wheels.rst#L95).

### Example

Section anchor. ^rst-b75e8bfac98c6241

Manifest file excerpt:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/python_wheels.rst#L104).

Generated files from `--split-platforms`:

- my_addon_with_wheels-1.0.0-windows_x64.zip
- my_addon_with_wheels-1.0.0-macos_x64.zip

**Note**
Even though there is a Linux-only wheel present, no Linux zip file is generated.
This happens because the `platforms` field only has Mac and Windows.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/extensions/python_wheels.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/advanced/extensions/python_wheels.html)
