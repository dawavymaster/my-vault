---
title: "Defaults"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: getting_started/configuration/defaults.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/configuration/defaults.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/configuration/defaults.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `splash-quick-start`. ^rst-50e8f16c6abab5bc

# Defaults

Section anchor. ^rst-f83f71248038f927

When you start Blender for the first time or update to a new version, the interactive region of
the [Splash Screen](../../interface/window_system/splash.md) is replaced with a few initial preferences to configure
how you interact with Blender.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/getting-started_configuration_defaults_preferences.png).
The initial preferences dialog.

**Note**
These options can always be changed later in the [Preferences](../../editors/preferences/index.md).

## Import Preferences From Previous Version

Section anchor. ^rst-602736de41147e77

Selecting this option will copy preferences from an older version of Blender. Doing so will copy preferences and
startup files from the previous version of Blender and load them. This will include installed add-ons and extensions.

The preferences need to be imported from previous versions because the configuration files of each Blender version are
stored in separate folders. Refer to the [Blender's Directory Layout](../../advanced/blender_directory_layout.md) page for the location of these
folders.

If you would like to start fresh with the new version, continue to [Create New Preferences](defaults.md#^rst-12ae4441dc6ebcc4).

**Note**
Some previous Blender add-ons and extensions may not be compatible with a new version of Blender, and choosing this
option may lead to errors on startup.  If this occurs, the recommended first step is to try [Loading Factory Settings](defaults.md#^rst-6e8ecc80bd80cae9).

## Create New Preferences

Section anchor. ^rst-12ae4441dc6ebcc4

**Language**
The language used in the user interface. The list is broken up into categories determining how complete the
translations are. More language preferences can be set in the
[Translation Preferences](../../editors/preferences/interface.md#^rst-4d1649c2336ccd73).

**Theme**
Choose between a light or dark theme for Blender. Themes can be customized more in the
[Preferences](../../editors/preferences/themes.md). Additional themes can be installed by visiting the
[Blender Extensions Platform ](https://extensions.blender.org/). This is optional, and will require internet
access.

**Keymap**
Presets for the default [keymap](../../editors/preferences/keymap.md) for Blender. Note that this manual assumes that
you use the default "Blender" keymap.

**:Blender:**
This is the default keymap. Read more about this keymap [here](../../interface/keymap/blender_default.md).
**:Blender 2.7x:**
This keymap is intended to match an older series of Blender versions and is designed for people upgrading who do
not want to learn the updated keymap.
**:Industry Compatible:**
This keymap is intended to match common commercial creation software and is intended for people who use many
different such applications. Read more about this keymap [here](../../interface/keymap/industry_compatible.md).

**Mouse Select**
Controls which mouse button, either right or left, is used to select items in Blender. The default is for selection
to use the left button.

**Spacebar Action**
Controls the action of **Spacebar**.
These and other shortcuts can be modified in the [keymap preferences](../../editors/preferences/keymap.md).

**:Play:**
Starts/stops [animation playback](../../animation/index.md).
This option is good for animation or video editing work.
**:Tools:**
Opens the Toolbar underneath the cursor to quickly change the active tool. This option is good if doing a lot of
modeling or rigging.
**:Search:**
Opens up the [Menu Search](../../interface/operators.md#^rst-40786cc9bf0e37da). This option is good for someone who is new to Blender
and is unfamiliar with its menus and shortcuts.

**Save New Preferences**
Saves the preferences set above and opens the regular [splash](../../interface/window_system/splash.md#^rst-31d58043e5d08e03).

## Saving Defaults

Section anchor. ^rst-351306f8774aef66

The preferences are automatically saved when changed. This behavior can be changed by following the instructions under
[Auto-Save Preferences](introduction.md#^rst-ac2d32efc6e09f57)

Changing the default startup file can be done via **File → Defaults → Save Startup File**. See
[Startup File](../../interface/window_system/topbar.md#^rst-54b716729db89484).

There are two areas where Blender's defaults are stored:

**Preferences**
The [Preferences](../../editors/preferences/introduction.md#^rst-8f79ccaac77ba7e3) file stores keymap, add-ons theme and other options.
**Startup File**
The [Startup File](../../interface/window_system/topbar.md#^rst-54b716729db89484) stores the scene and UI setup which are displayed at startup and when
creating a new file (**File → New**).

## Loading Factory Settings

Section anchor. ^rst-6e8ecc80bd80cae9

You can revert your customizations to Blender's defaults:

**Preferences**
The [Preferences](../../editors/preferences/introduction.md#^rst-8f79ccaac77ba7e3) Load Factory Settings.
**Startup File & Preferences**
**File → Defaults → Load Factory Settings**.

**Note**
After loading the factory settings, the preferences won't be auto-saved.

See [prefs-menu](../../editors/preferences/introduction.md#^rst-8f79ccaac77ba7e3) for details.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/configuration/defaults.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/getting_started/configuration/defaults.html)
