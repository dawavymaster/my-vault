---
title: "Undo & Redo"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/undo_redo.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/undo_redo.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/undo_redo.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

Reference anchor: `bpy.ops.ed`. ^rst-e6ea2084cc09e02b

# Undo & Redo

Section anchor. ^rst-58cc08e855cf0131

The tools listed below will let you roll back an accidental action,
redo your last action, or let you choose to recover to a specific point,
by picking from a list of recent actions recorded by Blender.

Reference anchor: `bpy.ops.ed.undo`. ^rst-dfc452f441b87282

## Undo

Section anchor. ^rst-babe550acf7405b1

**UI reference**
:Mode:      All Modes
:Menu:      **Edit → Undo**
:Shortcut:  **Ctrl-Z**
If you want to undo your last action, just press **Ctrl-Z**.

**See also**
[Memory & Limits Preferences](../editors/preferences/system.md#^rst-a82c543d377c4ece) to change undo settings.
Reference anchor: `bpy.ops.ed.redo`. ^rst-e1399bb43a0f8285

## Redo

Section anchor. ^rst-ae21f1a2796f0447

**UI reference**
:Mode:      All Modes
:Menu:      **Edit → Redo**
:Shortcut:  **Shift-Ctrl-Z**
To roll back the Undo action, press **Shift-Ctrl-Z**.

Reference anchor: `bpy.ops.screen.redo_last`. ^rst-aef268894086f8e8

## Adjust Last Operation

Section anchor. ^rst-53ce249be85b6363

**UI reference**
:Mode:      All Modes
:Menu:      **Edit → Adjust Last Operation...**
:Shortcut:  **F9**
You can tweak the parameters of an [operator](operators.md) after running it.
In editors that support it, there is a "head-up display" panel in the bottom left
based on the last performed operation.
Alternatively, you can create a pop-up with **F9** which does the same thing.

For example, if your last operation was a rotation in *Object Mode*,
Blender will show you the last value changed for the angle
(see Fig. [fig-interface-redo-last-object-mode](undo_redo.md#^rst-77382e3ec724d9c6) left),
where you can change your action back completely by typing **Numpad0** in the *Angle* Field.
There are other useful options, based on the operator,
and you cannot only Undo actions, but change them completely using the available options.

If you are in *Edit Mode*,
Blender will also change its contents based on your last action taken.
In the second example (on the right), the last operation was a Move in Object Mode;
but a *Scale* on a Face in Edit Mode, and, as you can see,
the contents of *Adjust Last Operation* are different, because of the mode (Edit Mode)
(See Fig. [fig-interface-redo-last-edit-mode](undo_redo.md#^rst-7eb1d093b270d81d) right).

**Table: Adjust Last Operation. — structured rows**
**Row 1**
**Column 1:**
Reference anchor: `fig-interface-redo-last-object-mode`. ^rst-77382e3ec724d9c6

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_undo-redo_redo-last-object-mode.png).
> Figure option: :width: 310px
Rotation (Object Mode, 60 degrees).

**Column 2:**
Reference anchor: `fig-interface-redo-last-edit-mode`. ^rst-7eb1d093b270d81d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_undo-redo_redo-last-edit-mode.png).
> Figure option: :width: 310px
Scale (Edit Mode, Resize face).

**Tip**
Some operations produce particularly useful results by using *Adjust Last Operation*.
For example, adding a Circle in the 3D Viewport; if you reduce the *Vertices* to three,
you get a perfect equilateral triangle.

**Tip**
The *Adjust Last Operation* region can be hidden by **View → Adjust Last Operation**.

Reference anchor: `bpy.ops.ed.undo_history`. ^rst-dcb4dda572e3ecd3

## Undo History

Section anchor. ^rst-8db885c472e2fd21

**UI reference**
:Mode:      All Modes
:Menu:      **Edit → Undo History**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_undo-redo_undo-history-menu.png).
> Figure option: :align: right
The Undo History menu.

There is also an Undo History of the last actions taken, recorded by Blender.

The top of the list corresponds to the most recent actions.
A small icon of a dot next to one of the entries indicates the current status.
Rolling back actions using the *Undo History* feature will take you back to
the action you choose. Much like how you can alternate between going backward in
time with *Undo* and then forward with *Redo*,
you can hop around on the Undo timeline as much as you want as long as you do not make a new change.
Once you do make a new change, the Undo History is truncated at that point.
Selecting one of the entries in the list takes the current status to that position.

Reference anchor: `bpy.ops.screen.repeat_last`. ^rst-fa16a6709d618444

## Repeat Last

Section anchor. ^rst-ec6cf17539323c7a

**UI reference**
:Mode:      All Modes
:Panel:     **Edit → Repeat Last**
:Shortcut:  **Shift-R**
The Repeat Last feature will repeat your last action when you press **Shift-R**.

In the example images below, we duplicated a *Monkey* mesh and moved it a bit.
Using repeat **Shift-R**, the *Monkey* was duplicated and moved a second time.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_undo-redo_repeat-last1.png).
Suzanne.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_undo-redo_repeat-last2.png).
After a **Shift-D** and move.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_undo-redo_repeat-last3.png).
After a **Shift-R**.

Reference anchor: `bpy.ops.screen.repeat_history`. ^rst-c8800b6c5763bc37

## Repeat History

Section anchor. ^rst-9841bf7c6224c46e

**UI reference**
:Mode:      All Modes
:Menu:      **Edit → Repeat History...**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_undo-redo_repeat-history-menu.png).
> Figure option: :align: right
The Repeat History menu.

The *Repeat History* feature will present you a list of the last repeated actions,
and you can choose the actions you want to repeat.
It works in the same way as the Undo History, explained above,
but the list contains only repeated actions.

> Source layout/condition: `container lead`. Content below is preserved without Sphinx layout/conditional evaluation.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/undo_redo.rst#L181).

**Important**
When you quit Blender, the complete list of user actions will be lost, even if you save your file before quitting.

**See also**
Troubleshooting section on [Recovering your lost work](../troubleshooting/recover.md).

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/undo_redo.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/undo_redo.html)
