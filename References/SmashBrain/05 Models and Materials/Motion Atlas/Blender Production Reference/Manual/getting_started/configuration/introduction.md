---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: getting_started/configuration/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/configuration/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/configuration/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

Here are some preferences that you may wish to set initially. See the section
[Preferences](../../editors/preferences/index.md) for the complete list of available settings. The shortcut
**Ctrl-Comma** can be used to quickly open the Preferences editor.

Reference anchor: `autosave-preferences`. ^rst-ac2d32efc6e09f57

## Auto-Save Preferences

Section anchor. ^rst-e21bfc3f1540c184

By default, a new Blender installation is set to auto-save changes to preferences, so you don't accidentally lose a
change you have made. To disable this behavior, perform these steps:

1. Open the Preferences dialog
2. Click on the small menu at the lower left (shown by 3 lines)
3. Uncheck the box next to "*Auto-Save Preferences*"
4. Click the "*Save Preferences*" button that will appear in the lower left of the dialog. **Don't forget this step,
    as the change will not be saved otherwise.**

To enable auto-save once again, simply follow steps 1-3 above and check the box in step 3.

## Language

Section anchor. ^rst-3f4899f101c72d37

Enable **Edit → Preferences → Interface → Translation**, and choose the *Language* and what to
translate from *Interface*, *Tooltips* and *New Data*.

See [prefs-interface-translation](../../editors/preferences/interface.md#^rst-4d1649c2336ccd73) for details.

## Input

Section anchor. ^rst-2c6149fd903d6266

If you have a compact keyboard without a separate number pad, enable
**Preferences → Input → Keyboard → Emulate Numpad**. This gives you the 3D view shortcuts regularly
used on the number pad.

If you do not have a middle mouse button, you can enable
**Preferences → Input → Mouse → Emulate 3 Button Mouse**. This allows you to hold the **Alt**
or **OSKey** key while dragging with the mouse, to orbit.

See [Configuring Peripherals](hardware.md) for more information about these options, and see
[Input Preferences](../../editors/preferences/input.md) for details on configuring their settings.

## File and Paths

Section anchor. ^rst-21dd4be5b2bd1b7b

At **Preferences → File Paths** you can set options such as what *Image Editor* (GIMP, Krita...) and
*Animation Player* to use.

The [temp-dir](../../advanced/blender_directory_layout.md#^rst-9b4f84683b24b892) sets where to store files such as temporary renders and auto-saves.

**Tip**
The `//` at the start of each path in Blender means the directory of the currently opened blend-file, used to
reference relative paths.

See [File Preferences](../../editors/preferences/file_paths.md) for details.

## Save & Load

Section anchor. ^rst-cf55130887015e85

If you trust the source of your blend-files, you can enable *Auto Run Python Scripts*. This option is meant to protect
you from malicious Python scripts in blend-files that you got from someone else. Many users turn this option on, as
advanced rigs tend to use scripts of some sort. **Use caution, as this is a global setting, and may allow potentially
malicious Python code from an untrusted source to run.**

See Save & Load [bpy.types.PreferencesFilePaths.use_scripts_auto_execute](../../editors/preferences/save_load.md#^rst-9e4523784c26ff4c) Preference.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/configuration/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/getting_started/configuration/introduction.html)
