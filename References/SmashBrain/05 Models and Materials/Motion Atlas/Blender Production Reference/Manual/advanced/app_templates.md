---
title: "Application Templates"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: advanced/app_templates.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/app_templates.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/app_templates.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

Reference anchor: `bpy.ops.wm.app_template`. ^rst-49c9d93d04981567

Reference anchor: `bpy.ops.preferences.app_template_install`. ^rst-257ff9e5a3e41525

Reference anchor: `app_templates`. ^rst-22911d5f3fb17f9f

# Application Templates

Section anchor. ^rst-f07faaa18f671928

## Usage

Section anchor. ^rst-9e5a99e7f6612544

Application templates are a feature that allows you to define a re-usable configuration
that can be selected to replace the default configuration,
without requiring a separate Blender installation or overwriting your personal settings.

Application templates can be selected from the splash screen or **File → New** submenu.
When there are no templates found the menu will not be displayed on the splash screen.

New application templates can be installed from the [topbar-blender_menu](../interface/window_system/topbar.md#^rst-b35785e0311e464d).
If you would like to keep the current application template active on restarting Blender, save your preferences.

### Motivation

Section anchor. ^rst-f43708c6e0bde9e0

In some cases it's not enough to write a single script or add-on,
and expect someone to replace their preferences and startup file, install scripts and change their keymap.

The goal of application templates is to support switching to a customized configuration
without disrupting your existing settings and installation.
This means people can build their own *applications* on top of Blender that can be easily distributed.

### Details

Section anchor. ^rst-4e163b6de724115c

An application template may define its own:

**Startup File**
The default file to load with this template.
**Preferences**
Only certain preferences from a template are used:

  - Themes.
  - Add-ons.
  - Keymaps.
  - Viewport lighting.
**Splash Screen**
Templates may provide their own splash screen image.
**Python Scripts**
While templates have access to the same functionality as any other scripts,
typical operations include:

  - Modifying and replacing parts of the user interface.
  - Defining new menus, keymaps and tools.
  - Defining a custom add-on path for template specific add-ons.

Templates also have their own user configuration, so saving a startup file while using a template
won't overwrite your default startup file.

### Directory Layout

Section anchor. ^rst-832b8878d3b54ea7

Templates may be located in one of two locations within the `scripts` directory.

**Template locations:**
| [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/app_templates.rst)
| [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/app_templates.rst)

User configuration is stored in a subdirectory:

**Without a template:**
| [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/app_templates.rst)
| [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/app_templates.rst)
**With a template:**
| [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/app_templates.rst)
| [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/app_templates.rst)

See [blender-directory-layout](blender_directory_layout.md#^rst-cfd169f1b9771b9c) for details on script and configuration locations.

**Hint: Troubleshooting Paths**
When creating an application template, you may run into issues where paths are not being found.
To investigate this you can log output of all of Blender's path look-ups.

Example command line arguments that load Blender with a custom application template
(replace `my_app_template` with the name of your own template):

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/app_templates.rst#L90).

You can then check the paths where attempts to access `my_app_template` are made.

### Command Line Access

Section anchor. ^rst-53a3743fe15dfe11

Using the [command-line arguments](command_line/arguments.md#^rst-ec7688a441fce5a4) you can setup a launcher
that opens Blender with a specific app template:

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/app_templates.rst#L103).

## Template Contents

Section anchor. ^rst-778baed9d78d1e7e

Each of the following files can be used for application templates but are optional.

**`startup.blend`**
Factory startup file to use for this template.
**`userpref.blend`**
Factory preferences file to use for this template.
When omitted preferences are shared with the default Blender configuration.

*(As noted previously, this is only used for a subset of preferences).*

**`splash.png`**
Splash screen to override Blender's default artwork (not including header text).
Note, this image must be a `1000x500` image.

**`__init__.py`**
A Python script which must contain `register` and `unregister` functions.

**Note**
Bundled blend-files `startup.blend` and `userpref.blend` are considered *Factory Settings*
and are never overwritten.

The user may save their own startup/preferences while using this template which will be stored
in their user configuration, but only when the template includes its own `userpref.blend` file.

The original template settings can be loaded using: *Load Template Factory Settings*
from the file menu in much the same way *Load Factory Settings* works.

## Template Scripts

Section anchor. ^rst-adc7041b394883a2

While app templates can use Python scripts,
they simply have access to the same APIs available for add-ons and any other scripts.

As noted above, you may optionally have an `__init__.py` in your app template.
This has the following advantages:

- Changes can be made to the startup or preferences, without having to distribute a blend-file.
- Changes can be made dynamically.

You could for example -- configure the template to check the number of processors,
operating system and memory, then set values based on this.

- You may enable add-ons associated with your template.

On activation a `register` function is called, `unregister` is called when another template is selected.

As these only run once, any changes to defaults must be made via handler.
Two handlers you are likely to use are:

- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/app_templates.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/app_templates.rst)

These allow you to define your own "factory settings", which the user may change,
just as Blender has its own defaults when first launched.

This is an example [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/app_templates.rst) file which defines defaults for an app template to use.

> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/app_templates.rst#L170).

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/advanced/app_templates.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/advanced/app_templates.html)
