---
title: "Themes"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/preferences/themes.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/themes.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/themes.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.Theme`. ^rst-e40028ebf35cea13

# Themes

Section anchor. ^rst-36afcef1fcb96fc1

The *Themes* section allows you to customize interface appearance and colors.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_preferences_section_themes.webp).
The colors for each editor can be set separately by simply selecting the editor you wish to
change in the multi-choice list at the left, and adjusting colors as required.
Notice that changes appear in real-time on your screen. In addition, details such as the dot size
in the *3D Viewport* or the *Graph Editor* can also be changed.

## Preset Management

Section anchor. ^rst-568044e60a332721

**Theme Presets**
Select the Theme from a list of predefined Themes.

Reference anchor: `bpy.ops.wm.interface_theme_preset_add`. ^rst-148eeb5b6c194ba6

**[icon omitted: add] Add Theme**
Adds a custom theme to the preset list.

Reference anchor: `bpy.ops.wm.interface_theme_preset_remove`. ^rst-21fa2957b8f97748

**[icon omitted: remove] Remove Theme**
Removes a custom theme from the preset list.

Reference anchor: `bpy.ops.wm.interface_theme_preset_save`. ^rst-02da0a918a354ea3

**[icon omitted: file_tick] Save Theme**
Save a custom theme in the preset list.

This will save the theme to an XML file in the [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/themes.rst) subdirectory of one of
the [configuration directories](../../advanced/blender_directory_layout.md).

Reference anchor: `bpy.ops.preferences.theme_install`. ^rst-8f3864b560724b42

**Install**
Load and apply a Blender XML theme file and add it to the list of theme presets.

Reference anchor: `bpy.ops.preferences.reset_default_theme`. ^rst-d8975ed04d1ed7ba

**Reset**
Reset to the default theme colors.

Blender comes bundled with a small selection of themes.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_preferences_themes_example.png).
This is an example of the theme *Blender Light*.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/themes.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/preferences/themes.html)
