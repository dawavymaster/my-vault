---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/preferences/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Editors; Preferences
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/introduction.rst#L3).

# Introduction

Section anchor. ^rst-59edf9a46f33fcf0

Reference anchor: `bpy.ops.screen.userpref_show`. ^rst-11f7aab206036f61

**UI reference**
:Menu:      **Edit → Preferences...**
:Shortcut:  **Ctrl-Comma**
This chapter explains how to change Blender's default configuration with the *Preferences* editor.

The Blender *Preferences* contains settings to control how Blender behaves.
At the left of the editor, the available options are grouped into sections.
A search field above the section list allows filtering preferences by name.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_preferences_section_interface.webp).
Blender Preferences window.

Reference anchor: `bpy.ops.preferences.copy_prev`. ^rst-b79f83b150e5f5a0

Reference anchor: `prefs-menu`. ^rst-8f79ccaac77ba7e3

## Managing Preferences

Section anchor. ^rst-c4bb9516b2bafc00

Default preferences are managed from the **☰** menu in the preferences window.

The following items are available in this menu:

**Auto-Save Preferences**
By default changes to preferences are saved on exit,
this allows changes to the keymap and Quick Favorites menu to be stored and used between
[Blender Sessions](../../glossary/index.md#^rst-31d4c714ada05ae2).

Reference anchor: `bpy.ops.wm.save_userpref`. ^rst-0228453fb330c774

When disabled, a *Save Preferences* button is shown to manually perform the operation.

Reference anchor: `bpy.ops.wm.read_userpref`. ^rst-b829ca4f56fdabec

**Revert to Saved Preferences**
Undoes any unsaved modifications, loading the previously saved state.

Reference anchor: `bpy.ops.wm.read_factory_userpref`. ^rst-c00c1c8d2161d540

**Load Factory Preferences**
Completely undo all the modifications made to the preferences,
resetting to the state used before making customizations.

**Note**
After running *Load Factory Preferences*, auto-save will be disabled for the current
[Session](../../glossary/index.md#^rst-81eb0d372066d4b0).

This allows you to switch back to the factory settings for testing
or following tutorials for example, without the risk of accidentally auto-saving
over the preferences you have manually configured.

If you wish to save these as your preferences, run *Save Preferences* manually.

**Note**
This only resets the preferences and will not affect settings stored in the startup file.
This includes app templates, area locations, and any Blender properties not part of the preferences.

These must be reverted through **File → Defaults**.

Reference anchor: `bpy.types.SpacePreferences.search_filter`. ^rst-fbde29f72d754368

## Searching Preferences

Section anchor. ^rst-98f42d676473d18c

The search field at the top of the Preferences editor filters sections and panels
based on the entered text.

Matching categories and panel headers are highlighted,
this makes it easy to locate specific settings in large sections.

- **Ctrl-F** focuses the search field.
- **Alt-F** clears the search text.

**Note**
The *Extensions* and *Add-ons* sections are excluded from this filter,
as they provide their own search functionality.

**Tip**
It can be valuable to make a backup of your preferences in the event that you lose your configuration.

See the [directory layout](../../advanced/blender_directory_layout.md)
section to see where your preferences are stored.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/preferences/introduction.html)
