---
title: "Default Keymap"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/keymap/blender_default.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/keymap/blender_default.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/keymap/blender_default.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Default Keymap

Section anchor. ^rst-2965e15034cedb67

While this isn't a comprehensive list,
this page shows common keys used in Blender's default keymap.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/keymap/blender_default.rst#L9).

## Selecting

Section anchor. ^rst-0677dd93aeb14e8d

Blender has two main selection modes: left-click select and right-click select.
See the [Select with Mouse Button](../../editors/preferences/keymap.md#^rst-dfafeb963e992c13) preference.

## Hovering

Section anchor. ^rst-7b8530c5c5e2f9c4

The following shortcuts can be pressed while hovering the mouse cursor
over an editable field.

Reference anchor: `keymap-common-properties`. ^rst-e6ec1d8d2c9703f2

### Properties

Section anchor. ^rst-9a876201842db5dd

**Table — structured rows**
Table option: :align: left
Table option: :width: 95%
Table option: :widths: 20 80
**Row 1**
**Column 1:**
**Ctrl-C**
**Column 2:**
Copy the (single) value of the field.
**Row 2**
**Column 1:**
**Ctrl-V**
**Column 2:**
Paste the (single) value of the field.
**Row 3**
**Column 1:**
**Ctrl-Alt-C**
**Column 2:**
Copy the entire vector or color of the field.
**Row 4**
**Column 1:**
**Ctrl-Alt-V**
**Column 2:**
Paste the entire vector or color of the field.
**Row 5**
**Column 1:**
**RMB**
**Column 2:**
Open the context menu.
**Row 6**
**Column 1:**
**Backspace**
**Column 2:**
Reset the value to its default.
**Row 7**
**Column 1:**
**Minus**
**Column 2:**
Invert the value's sign (multiply by -1.0).
**Row 8**
**Column 1:**
**Ctrl-Wheel**
**Column 2:**
Change the value in incremental steps.

For fields with a pop-up list of values, this cycles the value.
**Row 9**
**Column 1:**
**Return**
**Column 2:**
Activates menus and toggles checkboxes.
**Row 10**
**Column 1:**
**Alt**
**Column 2:**
Hold while editing values to apply the change to all selected items
(objects, bones, sequence-strips).

This can be used for number fields and toggles.

## Dragging

Section anchor. ^rst-2e6b8edd5b1b6910

The following shortcuts can be used while moving/rotating/scaling an object in the 3D Viewport,
dragging the slider of a value, and so on. Note that they should be pressed after starting
the drag, not before.

**Table — structured rows**
Table option: :align: left
Table option: :width: 95%
Table option: :widths: 20 80
**Row 1**
**Column 1:**
**Ctrl**
**Column 2:**
Snap to coarse increments, making it easier to (say) rotate an object by exactly 90°.
**Row 2**
**Column 1:**
**Shift**
**Column 2:**
Make the value change more slowly in response to mouse movement, giving you more precision.
**Row 3**
**Column 1:**
**Shift-Ctrl**
**Column 2:**
Snap to fine increments.

## General

Section anchor. ^rst-f360a528be4cd901

**Table — structured rows**
Table option: :align: left
Table option: :width: 95%
Table option: :widths: 20 80
**Row 1**
**Column 1:**
**Ctrl-O**
**Column 2:**
Open file.
**Row 2**
**Column 1:**
**Ctrl-S**
**Column 2:**
Save file.
**Row 3**
**Column 1:**
**Ctrl-N**
**Column 2:**
New file.
**Row 4**
**Column 1:**
**Ctrl-Z**
**Column 2:**
Undo.
**Row 5**
**Column 1:**
**Shift-Ctrl-Z**
**Column 2:**
Redo.
**Row 6**
**Column 1:**
**Ctrl-Q**
**Column 2:**
Quit.
**Row 7**
**Column 1:**
**F1**
**Column 2:**
Help *(context sensitive)*.
**Row 8**
**Column 1:**
**F2**
**Column 2:**
Rename active item.
**Row 9**
**Column 1:**
**F3**
**Column 2:**
[Menu Search](../operators.md#^rst-40786cc9bf0e37da).
**Row 10**
**Column 1:**
**F4**
**Column 2:**
File context menu.
**Row 11**
**Column 1:**
**F5** - **F8**
**Column 2:**
*Reserved for user actions.*
**Row 12**
**Column 1:**
**F9**
**Column 2:**
[Adjust Last Operation](../undo_redo.md#^rst-aef268894086f8e8).
**Row 13**
**Column 1:**
**F10**
**Column 2:**
*Reserved for user actions.*
**Row 14**
**Column 1:**
**F11**
**Column 2:**
Show render window.
**Row 15**
**Column 1:**
**F12**
**Column 2:**
Render the current frame.
**Row 16**
**Column 1:**
**Q**
**Column 2:**
Quick access (favorites).
**Row 17**
**Column 1:**
**Ctrl-Spacebar**
**Column 2:**
Toggle Maximize [Area](../window_system/areas.md).
**Row 18**
**Column 1:**
**Ctrl-PageUp** / **Ctrl-PageDown**
**Column 2:**
Next/previous [Workspace](../window_system/workspaces.md).
**Row 19**
**Column 1:**
**Spacebar**
**Column 2:**
User configurable; see [keymap-blender_default-spacebar_action](../../editors/preferences/keymap.md#^rst-a824ad41a5c149fd).
**Row 20**
**Column 1:**
**Shift-Ctrl-Spacebar**
**Column 2:**
Playback animation (reverse).

## Common Editing Keys

Section anchor. ^rst-01ad206d454fd498

**Table — structured rows**
Table option: :align: left
Table option: :width: 95%
Table option: :widths: 20 80
**Row 1**
**Column 1:**
**X**
**Column 2:**
Delete the selected item with a confirmation dialog.
**Row 2**
**Column 1:**
**Delete**
**Column 2:**
Delete the selected item without a confirmation dialog.

## Common Editor Keys

Section anchor. ^rst-cdbfd311eba55007

These keys are shared across editors such as the 3D Viewport, UV and Graph editor.

**Table — structured rows**
Table option: :align: left
Table option: :width: 95%
Table option: :widths: 20 80
**Row 1**
**Column 1:**
**A**
**Column 2:**
Select all.
**Row 2**
**Column 1:**
**Alt-A** /

Double-tap **A**
**Column 2:**
Select none.
**Row 3**
**Column 1:**
**Ctrl-I**
**Column 2:**
Invert selection.
**Row 4**
**Column 1:**
**H**
**Column 2:**
Hide selected items.
**Row 5**
**Column 1:**
**Shift-H**
**Column 2:**
Hide unselected items.
**Row 6**
**Column 1:**
**Alt-H**
**Column 2:**
Reveal hidden items.
**Row 7**
**Column 1:**
**T**
**Column 2:**
Toggle Toolbar.
**Row 8**
**Column 1:**
**N**
**Column 2:**
Toggle Sidebar.

## 3D Viewport Keys

Section anchor. ^rst-b0586a04cfc3689b

**Table — structured rows**
Table option: :align: left
Table option: :width: 95%
Table option: :widths: 20 80
**Row 1**
**Column 1:**
**MMB**
**Column 2:**
Orbit View
**Row 2**
**Column 1:**
**Shift-MMB**
**Column 2:**
Pan View
**Row 3**
**Column 1:**
**Ctrl-MMB**
**Column 2:**
Zoom View
**Row 4**
**Column 1:**
**Tab**
**Column 2:**
Toggle Edit mode.
**Row 5**
**Column 1:**
**Ctrl-Tab**
**Column 2:**
Toggle Pose mode for armatures, or show a [mode](../../editors/3dview/modes.md) switching pie menu for others.
**Row 6**
**Column 1:**
**1** - **3**
**Column 2:**
In Edit Mode, switch between editing vertices (**1**), edges (**2**), or faces (**3**).

Hold **Shift** to toggle one of these without disabling the others.

Hold **Ctrl** to alter how the selection is transformed from the old mode to the new.

See [Mesh Selection Modes](../../modeling/meshes/selecting/introduction.md) for details.
**Row 7**
**Column 1:**
**AccentGrave**
**Column 2:**
Show 3D Viewport navigation pie menu.
**Row 8**
**Column 1:**
**Ctrl-AccentGrave**
**Column 2:**
Toggle gizmos.
**Row 9**
**Column 1:**
**Shift-AccentGrave**
**Column 2:**
Start [Fly/Walk Navigation](../../editors/3dview/navigate/walk_fly.md#^rst-dfb50a324a3d29c3).

**See also: [3D Viewport Navigation](../../editors/3dview/navigate/navigation.md)**
## Animation

Section anchor. ^rst-1e1c36737b38237c

**Table — structured rows**
Table option: :align: left
Table option: :width: 95%
Table option: :widths: 20 80
**Row 1**
**Column 1:**
**I**
**Column 2:**
Insert a [keyframe](../../animation/keyframes/introduction.md).
**Row 2**
**Column 1:**
**Alt-I**
**Column 2:**
Clear the keyframe.
**Row 3**
**Column 1:**
**Shift-Alt-I**
**Column 2:**
Clear all keyframes.
**Row 4**
**Column 1:**
**Ctrl-D**
**Column 2:**
Assign a [driver](../../animation/drivers/introduction.md).
**Row 5**
**Column 1:**
**Ctrl-Alt-D**
**Column 2:**
Clear the driver.
**Row 6**
**Column 1:**
**K**
**Column 2:**
Add the property to the current
[keying set](../../animation/keyframes/keying_sets.md).
**Row 7**
**Column 1:**
**Alt-K**
**Column 2:**
Remove the property from the current keying set.

## Python Scripting

Section anchor. ^rst-21dde917b271d2a7

**Table — structured rows**
Table option: :align: left
Table option: :width: 95%
Table option: :widths: 20 80
**Row 1**
**Column 1:**
**Ctrl-C**
**Column 2:**
When pressed while hovering over an [operator button](../controls/buttons/buttons.md#^rst-699859019242f880),
copies its Python command to the clipboard. This command can then be used in the
[Python Console](../../editors/python_console.md) or in the [Text Editor](../../editors/text_editor.md)
when writing scripts.
**Row 2**
**Column 1:**
**Shift-Ctrl-C**
**Column 2:**
When pressed while hovering over a field, copies its relative data path (also available from
the context menu). Useful when writing drivers or scripts.
**Row 3**
**Column 1:**
**Shift-Ctrl-Alt-C**
**Column 2:**
When pressed while hovering over a field, copies its full data path.

## Platform Specific Keys

Section anchor. ^rst-e712212deb1dff65

### macOS

Section anchor. ^rst-126093a18ed4591a

The **Cmd** key can be used instead of **Ctrl** on macOS
for all but a few exceptions which conflict with the operating system.

List of additional macOS specific keys:

**Table — structured rows**
Table option: :align: left
Table option: :width: 95%
Table option: :widths: 20 80
**Row 1**
**Column 1:**
**Cmd-Comma**
**Column 2:**
Preferences.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/keymap/blender_default.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/keymap/blender_default.html)
