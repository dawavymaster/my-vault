---
title: "Selecting"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/selecting.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/selecting.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/selecting.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Selecting

Section anchor. ^rst-e7545d31ca34994d

By default, Blender uses **LMB** to select items.
This can be changed to **RMB** in the [Preferences](../editors/preferences/keymap.md).

Blender has several selection tools that can be used across the different editors.

**Note**
Some editors deviate from the keyboard shortcuts shown below. For example, most editors
use **Shift-LMB** to add a single item to the selection, but the
[Outliner](../editors/outliner/introduction.md) uses **Ctrl-LMB**.
Similarly, most editors use **Ctrl-RMB** for performing a *Lasso Select*,
but [node editors](controls/nodes/index.md) use **Ctrl-Alt-LMB**.

Most selection tools come in two variants, where one variant is available in the Toolbar
and the other in the *Select* menu. While the variants' names are almost identical
(such as *Select Box* in the Toolbar versus *Box Select* in the menu),
the way they work is a bit different. New users coming from other applications
will find the Toolbar variants to be the most familiar.

## Toolbar Selection Tools

Section anchor. ^rst-13024808af5bb273

All the Toolbar selection tools behave the same when clicking an item: they select it
(and deselect any previously selected items). If you hold **Shift** while clicking,
the item will be added to the selection (if it's not selected) or removed from the selection
(if it is selected).

What makes the tools different is what happens when you drag.

Reference anchor: `tool-select-tweak`. ^rst-c4f89ae9f1d6befc

### Tweak

Section anchor. ^rst-678646956b1185db

**UI reference**
:Tool:      **Toolbar → Tweak**
:Shortcut:  **W**
Dragging an item will move it around.

Reference anchor: `tool-select-box`. ^rst-f42d4cf6d347da01

### Select Box

Section anchor. ^rst-15e7d9935cf814eb

**UI reference**
:Tool:      **Toolbar → Select Box**
:Shortcut:  **W**
Dragging will create a rectangle, and select all the items that are partially or completely inside it
once you release. (Any other items will be deselected.)

Holding **Shift** while dragging will add the items to the selection.
Holding **Ctrl** will remove them.

While dragging, you can additionally hold **Spacebar** to move the rectangle around with the mouse.

**Table: Select Box example (Edit Mode). — structured rows**
**Row 1**
**Column 1:**
Reference anchor: `fig-mesh-select-basics-start`. ^rst-990f275f9471bd5a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_selecting_border-select1.png).
> Figure option: :width: 200px
Start.

**Column 2:**
Reference anchor: `fig-mesh-select-basics-selecting`. ^rst-1bfdba662b792536

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_selecting_border-select2.png).
> Figure option: :width: 200px
Selecting vertices.

**Column 3:**
Reference anchor: `fig-mesh-select-basics-complete`. ^rst-9fff3715a494f4fc

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_selecting_border-select3.png).
> Figure option: :width: 200px
Complete.

Reference anchor: `tool-select-circle`. ^rst-d9e1d5be3d69e6f7

### Select Circle

Section anchor. ^rst-9263e5e38dc8890c

**UI reference**
:Tool:      **Toolbar → Select Circle**
:Shortcut:  **W**
Dragging will select all the items which the circle passed over.
Items which you didn't pass over will be deselected.

Holding **Shift** while dragging will add the items to the selection.
Holding **Ctrl** will remove them.

You can change the radius of the circle in the tool settings (which can be found
in the area header, the Tool tab of the Sidebar **N**, or the Active Tool tab
of the [Properties editor](../editors/properties_editor.md)).

**Note**
In [Object Mode](../editors/3dview/modes.md): unlike *Select Box*,
which selects objects as soon as the box covers any part of their geometry,
*Select Circle* only selects objects if the circle passes over their origin point.
The origin is shown as an orange dot for selected objects but is invisible for unselected ones,
unless "Origins (All)" is enabled in the [Viewport Overlays](../editors/3dview/display/overlays.md).

This difference in behavior does not apply to the other modes
(like Edit Mode and Pose Mode).

**Table: Select Circle example (Edit Mode). — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_selecting_circle-select1.png).
> Figure option: :width: 320px
Start.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_selecting_circle-select2.png).
> Figure option: :width: 320px
Selecting vertices.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_selecting_circle-select3.png).
> Figure option: :width: 320px
Complete.

Reference anchor: `tool-select-lasso`. ^rst-068bcebe14fcaa6f

### Select Lasso

Section anchor. ^rst-0bfe01a1621a3663

**UI reference**
:Tool:      **Toolbar → Select Lasso**
:Shortcut:  **W**
Dragging will create a freeform shape, and select all the items inside it once you release.
(Any other items will be deselected.)

Holding **Shift** while dragging will add the items to the selection.
Holding **Ctrl** will remove them.

While dragging, you can additionally hold **Spacebar** to move the shape around with the mouse.

**Note**
*Select Lasso* behaves the same as *Select Circle* in that
it only looks at origin points in Object Mode.

**Table: Select Lasso example (Edit Mode). — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_selecting_lasso-select1.png).
> Figure option: :width: 200px
Start.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_selecting_lasso-select2.png).
> Figure option: :width: 200px
Selecting vertices.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_selecting_lasso-select3.png).
> Figure option: :width: 200px
Complete.

### Selection Modes

Section anchor. ^rst-0d82327a428cc54d

**UI reference**
:Tool:      Select Tools
:Panel:     **Tool Settings → Mode**
Each of the Toolbar selection tools has a mode to configure
how it interacts with existing selections.
Note that not every tool supports all of these modes.

**Set**
Sets a new selection (the previous selection is discarded).
This is the default.
**Extend**
Adds newly selected items to the existing selection.
**Subtract**
Removes newly selected items from the existing selection.
**Invert **Ctrl-I****
Inverts the selection (unselected items become selected and vice versa).
**Intersect**
Selects items that intersect with the existing selection.

## Menu Selection Tools

Section anchor. ^rst-2bc97d56630affcf

These tools are variants of the previously described ones.
They're available in the menu rather than the Toolbar
and work slightly differently.

Reference anchor: `bpy.ops.*.select_box`. ^rst-a9dcca8b5079732f

### Box Select

Section anchor. ^rst-ee9355d702468a23

**UI reference**
:Menu:      **Select → Box Select**
:Shortcut:  **B**
To use this tool, you first activate the menu item or keyboard shortcut
and then drag a box as usual. Unlike *Select Box*, the default behavior
here is to add the items inside the box to the selection.
(The ones outside the box are not deselected.)

To remove the items inside the box from the selection,
hold **Shift**, or drag with **MMB** instead.

While dragging, you can additionally hold **Spacebar** to move the box around with the mouse.

Reference anchor: `bpy.ops.*.select_circle`. ^rst-620302cd33112670

### Circle Select

Section anchor. ^rst-27bef16cd2faefd6

**UI reference**
:Menu:      **Select → Circle Select**
:Shortcut:  **C**
To use this tool, you first activate the menu item or keyboard shortcut
and then drag a circle around as usual. Unlike *Select Circle*, the default
behavior here is to add the items inside the circle to the selection.
(The ones outside the circle are not deselected.)

To remove the items inside the circle from the selection,
hold **Shift**, or drag with **MMB** instead.

You can change the radius of the circle by scrolling with the **Wheel**
or using the **NumpadPlus** and **NumpadMinus** keys.

Once activated, *Circle Select* stays active: you can release the mouse button
and start dragging somewhere else without having to press **C** again.
At the same time, however, it blocks all other parts of Blender while it's active.
To deactivate the tool again, press **RMB**, **Return**, or **Esc**.

Reference anchor: `bpy.ops.*.select_lasso`. ^rst-d71409a5838f4312

### Lasso Select

Section anchor. ^rst-bcb5cadfc0a95f9c

**UI reference**
:Menu:      **Select → Lasso Select**
:Shortcut:  **Ctrl-RMB**
To use this tool, you first activate the menu item and drag a freeform shape
around the item(s) you want to select with **LMB**. The menu lets you choose
whether to set, extend or reduce the selection.

Alternatively, you can immediately start dragging with **Ctrl-RMB**.
Unlike *Select Lasso*, the default behavior then is to add the items inside
the lasso to the selection. (The ones outside the lasso are not deselected.)

To remove the items inside the lasso from the selection,
drag with **Shift-Ctrl-RMB** instead.

While dragging, you can additionally hold **Spacebar** to move the lasso
around with the mouse.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/selecting.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/selecting.html)
