---
title: "Godot 4.7 - ThemeDB"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_themedb.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_themedb.rst) · [Unmodified local source](../../Source%20Files/classes/class_themedb.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ThemeDB


**Inherits:** [Object](class_object.md)

A singleton that provides access to static information about [Theme](class_theme.md) resources used by the engine and by your project.



## Description


This singleton provides access to static information about [Theme](class_theme.md) resources used by the engine and by your projects. You can fetch the default engine theme, as well as your project configured theme.

**ThemeDB** also contains fallback values for theme properties.



## Properties




```text
+-----------------------------------+------------------------------------------------------------------------+---------+
| :ref:`float<class_float>`         | :ref:`fallback_base_scale<class_ThemeDB_property_fallback_base_scale>` | ``1.0`` |
+-----------------------------------+------------------------------------------------------------------------+---------+
| :ref:`Font<class_Font>`           | :ref:`fallback_font<class_ThemeDB_property_fallback_font>`             |         |
+-----------------------------------+------------------------------------------------------------------------+---------+
| :ref:`int<class_int>`             | :ref:`fallback_font_size<class_ThemeDB_property_fallback_font_size>`   | ``16``  |
+-----------------------------------+------------------------------------------------------------------------+---------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`fallback_icon<class_ThemeDB_property_fallback_icon>`             |         |
+-----------------------------------+------------------------------------------------------------------------+---------+
| :ref:`StyleBox<class_StyleBox>`   | :ref:`fallback_stylebox<class_ThemeDB_property_fallback_stylebox>`     |         |
+-----------------------------------+------------------------------------------------------------------------+---------+
```




## Methods




```text
+---------------------------+------------------------------------------------------------------------+
| :ref:`Theme<class_Theme>` | :ref:`get_default_theme<class_ThemeDB_method_get_default_theme>`\ (\ ) |
+---------------------------+------------------------------------------------------------------------+
| :ref:`Theme<class_Theme>` | :ref:`get_project_theme<class_ThemeDB_method_get_project_theme>`\ (\ ) |
+---------------------------+------------------------------------------------------------------------+
```



----



## Signals




**fallback_changed**\ (\ ) `🔗`

Emitted when one of the fallback values had been changed. Use it to refresh the look of controls that may rely on the fallback theme items.


----



## Property Descriptions






- |void| **set_fallback_base_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_fallback_base_scale**\ (\ )

The fallback base scale factor of every [Control](class_control.md) node and [Theme](class_theme.md) resource. Used when no other value is available to the control.

See also [Theme.default_base_scale](class_theme.md).


----





- |void| **set_fallback_font**\ (\ value\: [Font](class_font.md)\ )
- [Font](class_font.md) **get_fallback_font**\ (\ )

The fallback font of every [Control](class_control.md) node and [Theme](class_theme.md) resource. Used when no other value is available to the control.

See also [Theme.default_font](class_theme.md).


----





- |void| **set_fallback_font_size**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_fallback_font_size**\ (\ )

The fallback font size of every [Control](class_control.md) node and [Theme](class_theme.md) resource. Used when no other value is available to the control.

See also [Theme.default_font_size](class_theme.md).


----





- |void| **set_fallback_icon**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_fallback_icon**\ (\ )

The fallback icon of every [Control](class_control.md) node and [Theme](class_theme.md) resource. Used when no other value is available to the control.


----





- |void| **set_fallback_stylebox**\ (\ value\: [StyleBox](class_stylebox.md)\ )
- [StyleBox](class_stylebox.md) **get_fallback_stylebox**\ (\ )

The fallback stylebox of every [Control](class_control.md) node and [Theme](class_theme.md) resource. Used when no other value is available to the control.


----



## Method Descriptions





Returns a reference to the default engine [Theme](class_theme.md). This theme resource is responsible for the out-of-the-box look of [Control](class_control.md) nodes and cannot be overridden.


----




Returns a reference to the custom project [Theme](class_theme.md). This theme resources allows to override the default engine theme for every control node in the project.

To set the project theme, see [ProjectSettings.gui/theme/custom](class_projectsettings.md).

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Object](class_object.md) · [Theme](class_theme.md) · [float](class_float.md) · [Font](class_font.md) · [int](class_int.md) · [Texture2D](class_texture2d.md) · [StyleBox](class_stylebox.md) · [Control](class_control.md) · [ProjectSettings](class_projectsettings.md)
