---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: advanced/scripting/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-8c2052feef70bd4b

Python is an interpreted, interactive, object-oriented programming language.
It incorporates modules, exceptions, dynamic typing, very high-level dynamic data types, and classes.
Python combines remarkable power with very clear syntax.

Python scripts are a versatile way to extend Blender functionality.
Most areas of Blender can be scripted, including animation, rendering, import and export,
object creation and automating repetitive tasks.

To interact with Blender, scripts can make use of
the tightly integrated API (Application Programming Interface).

## General Information

Section anchor. ^rst-31b66392e38c7386

Links that are useful while writing scripts:

- [Python.org ](https://www.python.org/)
-- General information about Python.
- [Blender Python API ](https://docs.blender.org/api/current/)
-- Official API documentation. Use this for referencing while writing scripts.
- [API Introduction ](https://docs.blender.org/api/current/info_quickstart.html)
-- A short introduction to get you started with the API. Contains examples.

Links that deal with distributing your scripts:

- [Creating Add-ons ](https://developer.blender.org/docs/handbook/addons/guidelines/)
-- Add-ons are used to encapsulate and distribute scripts.
- [Creating Extensions](../extensions/getting_started.md#^rst-a068aae099629583)
-- Share add-ons on the [Blender Extensions ](https://extensions.blender.org/) platform.

## Getting Started

Section anchor. ^rst-074e239ff562b829

### Manual links
The following links take you from the basics to the more advanced
concepts of Python scripting for Blender.

- [Text Editor](../../editors/text_editor.md)
- [Python Console](../../editors/python_console.md)
- [Info Editor](../../editors/info_editor.md)

### External links
Here are external links containing a lot of good information
to start learning how to write scripts for Blender:

- [Python API: Quickstart ](https://docs.blender.org/api/current/info_quickstart.html)
- [CG Cookie: Blender 2.8 Python Scripting Superpowers for Non-Programmers ](https://cgcookie.com/posts/blender-2-8-python-scripting-superpowers-for-non-programmers)
- [Olav3D Tutorials: 3D Programming for Beginners Using Python ](https://www.youtube.com/watch?v=rHzf3Dku_cE)
- [Blender Artists: Python Support Forum ](https://blenderartists.org/c/coding/python-support)

## Extending Blender

Section anchor. ^rst-542f117222a44c48

### Add-ons

Section anchor. ^rst-bcb9256eeaa9977b

Add-ons are scripts that enable Blender to gain extra functionality;
they can be enabled from the [Preferences](../../editors/preferences/extensions.md).

Outside of the Blender executable, there are hundreds of add-ons written by many people:

- Officially supported add-ons are bundled with Blender.
- Other add-ons are provided by [Blender Extensions ](https://extensions.blender.org/)
which aren't part of official releases.
Many of them work reliably and are very useful but are not yet ensured to be stable for release.

**See also**
See [Add-ons](../../addons/index.md) for documentation on add-ons included with Blender.

### Scripts

Section anchor. ^rst-166a6933905d5ee9

Apart from add-ons, there are several other types of scripts that extend Blender's functionality:

**:Modules:**
Utility libraries for import into other scripts.
**:Presets:**
Settings for Blender's tools and key configurations.
**:Startup:**
These files are imported when starting Blender.
They define most of Blender's UI, as well as some additional core operators.
**:Custom Scripts:**
In contrast to add-ons, they are typically intended for one-time execution via
the [Text Editor](../../editors/text_editor.md).

### Saving your own Scripts

Section anchor. ^rst-0f070b95802cf1c2

#### File Location

Section anchor. ^rst-a4298153fd1d119d

All scripts are loaded from the `scripts` folder of
the [local, system and user paths](../blender_directory_layout.md#^rst-cfd169f1b9771b9c).

You can setup an additional search path for scripts in
[prefs-file-paths](../../editors/preferences/file_paths.md#^rst-313f6e7a23479742) **Preferences → File Paths**.

#### Installation

Section anchor. ^rst-b5454dec96ea2c4e

Add-ons are conveniently installed through Blender in the [Preferences](../../editors/preferences/extensions.md).
Click the **Install...** button and select the `.zip` file.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/scripting/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/advanced/scripting/introduction.html)
