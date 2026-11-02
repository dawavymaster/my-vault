---
title: "Menus"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/buttons/menus.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/buttons/menus.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/buttons/menus.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.Menu`. ^rst-d2fd321d51499d6e

# Menus

Section anchor. ^rst-a05ce843a13bb0b9

Blender uses a variety of different menus for accessing options and [Operators](../../operators.md).
Menus can be interacted with in the following ways:

**Mouse selection**
**LMB** on the desired item.
**Numerical selection**
You can use the number keys or numpad to input an item in the list to select.
For example, **Numpad1** will select the first item and so on.

If a menu is too large to fit on the screen, a small
scrolling triangle appears on the top or bottom.
Scrolling is done by moving the mouse above or below this triangle.

### Shortcuts
- Use **Wheel** while hovering with the mouse.
- Arrow keys can be used to navigate.
- Each menu item has an underlined character which can be pressed to activate it.
- Number keys or numpad can also be used to activate menu items.
(**1** for the first menu item, **2** for the second etc.
For larger menus, **Alt-1** activates the 11th and so on, up to **Alt-0** for the 20th.)
- Press **Return** to activate the selected menu item.
- Press **Esc** to close the menu without activating any menu item. This can also be
done by moving the mouse cursor far away from the menu, or by **LMB** clicking anywhere
outside of it.

Reference anchor: `bpy.types.UIPopupMenu`. ^rst-1bd820c7e6a36e7a

## Popup Menus

Section anchor. ^rst-a2909d8db1011cce

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_buttons_menus_menu-button.png).
> Figure option: :align: right
> Figure option: :figwidth: 200px
Image menu in the Header of the Image editor.

Popup menus list [Operators](../../operators.md) which can be executed by selecting with **LMB**
or using the generated shortcut indicated by the underlined character of the operator name.
All menu entries show any relevant shortcut keys, which can be executed without opening the menu.

Reference anchor: `bpy.ops.wm.search_single_menu`. ^rst-cb5fea1727349210

All popup menus can be searched by pressing **Spacebar** and typing the name of the operator in the menu.
If a popup menu has "Search" as one of the items, the menu can be searched without having to press **Spacebar**
first.

All popup menus of an editor can be searched using the [bpy.ops.wm.search_menu](../../operators.md#^rst-40786cc9bf0e37da) feature.

### Collapsing Menus

Section anchor. ^rst-fd0fb84c675eb44b

Sometimes it's helpful to gain some extra horizontal space in the header by collapsing menus.
This can be accessed from the header context menu:
click **RMB** on the header and uncheck the *Show Menus checkbox*.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_buttons_menu_header_uncheck_show_menus_checkbox.png).
Right-click on any of the header menus.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_buttons_menus_header-menu-collapsed.png).
Access the menu from the collapsed icon.

## Select Menus

Section anchor. ^rst-4eefee6d5a7527b8

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_buttons_menus_select-menu.png).
> Figure option: :align: right
> Figure option: :figwidth: 150px
The 3D Viewport Mode Select menu.

A *Select Menu* (or "selector") allows you to choose from a predefined list of options.
It appears as a text label and/or icon with a down arrow on the right.

Click with **LMB** to open the menu and choose an option.
The selected option will then appear inside the button.
You can also cycle through options without opening the menu
by scrolling on top of the button with **Ctrl-Wheel**.

### Expanded View

Section anchor. ^rst-7b22fc87a811c1a1

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_buttons_buttons_radio.png).
> Figure option: :align: right
> Figure option: :figwidth: 150px
Expanded menu view.

Some select menus use an expanded layout to show all available options at once.
In this view, the active option is highlighted with a colored background.

In certain cases, you can select multiple options by holding **Shift** and clicking with **LMB**.

Reference anchor: `bpy.types.UIPopover`. ^rst-ae9415f525d0f403

## Popover Menus

Section anchor. ^rst-5b6e558f572562b4

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_buttons_menus_popup-menu.png).
> Figure option: :align: right
> Figure option: :figwidth: 200px
The Transform Orientations popover menu.

Popover menus are similar to Select Menus, but can show more varied content
such as a title, buttons, sliders, etc.

> Source layout/condition: `container lead`. Content below is preserved without Sphinx layout/conditional evaluation.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/buttons/menus.rst#L127).

Reference anchor: `bpy.ops.buttons.context_menu`. ^rst-eaed45356baa01fa

Reference anchor: `bpy.ops.screen.region_context_menu`. ^rst-4fecf385267555d5

## Context Menu

Section anchor. ^rst-16e9b6a41a4f6b2c

Context menus are pop-ups that can be opened with **RMB**.
In most editors, it's also possible to use the **Menu** key.
The contents of the menu depend on the location of the mouse pointer.

When invoked in an editor, the menu contains a list of operators sensitive to the editor's mode.
When invoked over buttons and properties, common options include:

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/buttons/menus.rst#L143).

**Single**
Apply the change to a single value of a set (e.g. only the X coordinate of an object's Location).
**All**
Apply the change to all values in a set (e.g. all coordinates of an object's Location).

Reference anchor: `bpy.ops.ui.reset_default_button`. ^rst-a1a744f9d31ef7fa

**Reset to Default Value(s) **Backspace****
Replaces the current value by the default.

Reference anchor: `bpy.ops.ui.copy_data_path_button`. ^rst-54ee33f61f371b18

**Copy Data Path **Shift-Ctrl-C****
Copies the Python property data path, relative to the data-block.
Useful for Python scripting.

**Copy Full Data Path **Shift-Ctrl-Alt-C****
Copies the full Python property data path including any needed context information.

**Copy As New Driver**
Creates a new driver using this property as input, and copies it to the clipboard.
Use *Paste Driver* to add the driver to a different property, or *Paste Driver Variables*
to extend an existing driver with a new input variable.

**Copy To Selected**
Copies the property value to the selected object's corresponding property.
A use case is if the Properties context is pinned.

**Assign Shortcut**
Lets you define a keyboard or mouse shortcut for an operation.
To define the shortcut you must first move the mouse cursor over the button that pops up.
When "Press a key" appears you must press and/or click the desired shortcut.
Press **Esc** to cancel.

**See also**
[Keymap](../../keymap/index.md).
**Change Shortcut**
Lets you redefine the shortcut.

**Remove Shortcut**
Unlinks the existing shortcut.

**Open File Location, Open Location Externally**
Opens the containing folder using the operating system's file manager.

**Online Manual **F1****
Opens an online page of the Blender Manual in a web browser.

**Online Python Reference**
Context-sensitive access to
the [Python API Reference ](https://docs.blender.org/api/current/).

**Edit Source**
For UI development -- Creates a text data-block with the source code associated with the control,
in case the control is based on a Python script.
In the Text Editor it points at the code line where the element is defined.

**Edit Translation**
For UI development -- Points at the translation code line.

Reference anchor: `bpy.types.UIPieMenu`. ^rst-95d4c7eb5621a67b

## Pie Menus

Section anchor. ^rst-2b46d2de2794e484

A pie menu is a menu whose items are spread radially around the mouse.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_buttons_menus_pie-menu.png).
> Figure option: :align: center
The 3D Viewport Mode Pie menu.

**Tip**
The fastest way to operate a Pie menu is to press down the key(s) that
invoke the menu, move the mouse slightly towards a selection, and
release the key(s) to activate the selection.

Releasing the key without moving the mouse will keep the menu open so you
can click the desired item.
If you do move the mouse before releasing, the item closest to the mouse
will be activated instantly.

An open disc widget at the center of the pie menu shows
the current direction of the pie menu. The selected item is also highlighted.
A pie menu will only have a valid direction for item selection
if the mouse is touching or extending beyond the disc widget at the center of the menu.

Pie menu items support key accelerators, which are the letters underlined on each menu item.
Number keys can also be used.

If there are sub-pies available, it is indicated by a plus icon.

**See also**
[Pie menu settings](../../../editors/preferences/interface.md#^rst-a37ea14217050c17).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/buttons/menus.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/buttons/menus.html)
