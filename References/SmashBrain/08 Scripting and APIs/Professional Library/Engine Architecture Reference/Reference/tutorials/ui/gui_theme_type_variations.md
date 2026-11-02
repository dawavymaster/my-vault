---
title: "Godot 4.7 - Theme type variations"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/ui/gui_theme_type_variations.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/gui_theme_type_variations.rst) · [Unmodified local source](../../../Source%20Files/tutorials/ui/gui_theme_type_variations.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Theme type variations


When designing a user interface there may be times when a [Control](../../classes/class_control.md) node
needs to have a different look than what is normally defined by a [Theme](../../classes/class_theme.md).
Every control node has theme property overrides, which allow you to redefine the styling for
each individual UI element.


[Source figure: themecheck.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/themecheck.webp)


This approach quickly becomes hard to manage, if you need to share the same custom look
between several controls. Imagine that you use gray, blue, and red variants of [Button](../../classes/class_button.md)
throughout your project. Setting it up every time you add a new button element to your interface
is a tedious task.

To help with the organization and to better utilize the [power of themes](gui_skinning.md)
you can use theme type variations. These work like normal theme types, but instead
of being self-sufficient and standalone they extend another, base type.

Following the previous example, your theme can have some styles, colors, and fonts
defined for the `Button` type, customizing the looks of every button element in your UI.
To then have a gray, red, or blue button you would create a new type, e.g. `GrayButton`, and
mark it as a variation of the base `Button` type.

Type variations can replace some aspects of the base type, but keep others.
They can also define properties that the base style hasn't defined. For example,
your `GrayButton` can override the `normal` style from the base `Button`
and add `font_color` that `Button` has never defined. The control will use
a combination of both types giving priority to the type variation.


**Note:** 

   The way controls resolve what theme items they use from each type and each
   theme is better described in the [Customizing a project](gui_skinning.md)
   section of the "Introduction to GUI skinning" article.


## Creating a type variation


To create a type variation open the theme editor, then click the plus icon
next to the **Type** dropdown on the right side of the editor. Type in what
you want to name your theme type variation in the text box, then click **Add Type**.

Below the **Type** dropdown are the property tabs. Switch to the tab with a wrench
and screwdriver icon.


[Source figure: base_type.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/ui/img/base_type.webp)


Click on the plus icon next to the **Base Type** field. You can select the base type
there, which would typically be the name of a control node class (e.g., `Button`, `Label`, etc).
Type variations can also chain and extend other type variations. This works in the
same way control nodes inherit styling of their base class. For example, `CheckButton`
inherits styles from `Button` because corresponding node types extend each other.

After you select the base type, you should now be able to see its properties on the other
tabs in the theme editor. You can edit them as usual.


## Using a type variation


Now that a type variation has been created you can apply it to your nodes.
In the inspector dock, under the **Theme** property of a control node,
you can find the **Theme Type Variation** property. It is empty by default,
which means that only the base type has an effect on this node.

You can either select a type variation from a dropdown list, or input its name
manually. Variations appear on the list only if the type variation belongs to
the project-wide theme, which you can configure in the project settings. For
any other case you have to input the name of the variation manually. Click on
the pencil icon to the right. Then type in the name of the type variation and click the
check mark icon or press enter. If a type variation with that name exists it
will now be used by the node.

Related: [UI hub](../../../Topic%20Hubs/UI.md) · [Library index](../../../INDEX.md) · [Control](../../classes/class_control.md) · [Theme](../../classes/class_theme.md) · [Button](../../classes/class_button.md) · [Introduction to GUI skinning](gui_skinning.md)
