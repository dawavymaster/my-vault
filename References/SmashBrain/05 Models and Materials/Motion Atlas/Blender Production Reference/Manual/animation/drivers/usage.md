---
title: "Usage"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/drivers/usage.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/usage.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/usage.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Usage

Section anchor. ^rst-efc886711c4617fa

Drivers can be added to properties via their context menu, a shortcut, copy-pasted,
or by typing an expression directly into the property's value.

After adding drivers, they are usually modified in the [Drivers editor](../../editors/drivers_editor.md),
or via a simplified *Edit Driver* popover invoked from the property context menu.

Reference anchor: `bpy.ops.anim.driver_button_add`. ^rst-26c1af7373c1cc6c

## Add Driver

Section anchor. ^rst-5442545c4765c8d0

**UI reference**
:Menu:      **Context menu → Add Driver**
:Shortcut:  **Ctrl-D**
The usual way to add a driver to a property is to **RMB** click a property,
then choose *Add Driver* in the context menu.
Drivers can also be added by pressing **Ctrl-D** with the mouse over the property.

This operation adds a driver with a single variable (which needs to be filled in),
and displays the *Edit Driver* popover.

Reference anchor: `bpy.ops.anim.driver_button_edit`. ^rst-cc406cc7552e9d98

## Edit Driver

Section anchor. ^rst-9352a8312197b558

**UI reference**
:Menu:      **Context menu → Edit Driver**
Displays a popover window that allows editing the custom expression and input variables
of the driver without opening the full *Drivers Editor*.

Many drivers don't use their [F-Curve](../../editors/graph_editor/fcurves/introduction.md)
component, so this reduced interface is sufficient.

Reference anchor: `bpy.ops.screen.drivers_editor_show`. ^rst-9cc63f7e03868410

## Open Drivers Editor

Section anchor. ^rst-8b53c6b859524b4f

**UI reference**
:Menu:      **Context menu → Open Drivers Editor**
Opens a new window with the *Drivers Editor* and
selects the driver associated with the property.

Reference anchor: `bpy.ops.anim.copy_driver_button`. ^rst-d189266de71fe249

Reference anchor: `bpy.ops.anim.paste_driver_button`. ^rst-0e21200ce667f1fc

## Copy & Paste

Section anchor. ^rst-86c161af7374fb4d

**UI reference**
:Menu:      **Context menu → Copy Driver**
:Menu:      **Context menu → Paste Driver**
Drivers can be copied and pasted via the context menu.
When adding drivers with the same settings, this can save time modifying settings.

Reference anchor: `bpy.ops.ui.copy_driver_to_selected_button`. ^rst-2d2921f0015dfee4

## Copy Driver to Selected

Section anchor. ^rst-3f95ecef660bc997

**UI reference**
:Menu:      **Context menu → Copy Drivers to Selected**
:Menu:      **Context menu → Copy Driver to Selected**
:Menu:      **Context menu → Copy All Drivers to Selected**
Copy the property's driver from the active item to the same
property of all selected items, if the same property exists.

Reference anchor: `bpy.ops.ui.copy_as_driver_button`. ^rst-b1da72741e0aed9d

## Copy As New Driver

Section anchor. ^rst-efcbbdc61e3d801f

**UI reference**
:Menu:      **Context menu → Copy As New Driver**
A driver that sets the property value to the value of a different property can be
quickly created by using the *Copy As New Driver* context menu option of the input
property, and then pasting the result onto the output property via *Paste Driver*.

It is also possible to add the new driver variable to an existing driver using
the [Paste Driver Variables](drivers_panel.md#^rst-b115c8ad88f39059) button in the editor panel.

## Expression

Section anchor. ^rst-fb1827cc948e07b4

This is a quick way to add drivers with a scripted expression.
First click the property you want to add a driver to, then type a hash `#` and a scripted expression.

Some examples:

- `#frame`
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/usage.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/usage.rst)
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/usage.rst)

Reference anchor: `bpy.ops.anim.driver_button_remove`. ^rst-03d95ed74d408192

## Removing Drivers

Section anchor. ^rst-546c1e53d049fbc7

**UI reference**
:Menu:      **Context menu → Delete Driver(s)**
:Menu:      **Context menu → Delete Single Driver**
:Shortcut:  **Ctrl-Alt-D**
Removes driver(s) associated with the property, either for the single selected property
or sub-channel, or all components of a vector.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/usage.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/drivers/usage.html)
