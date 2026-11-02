---
title: "Operators"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/operators.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/operators.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/operators.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Operators

Section anchor. ^rst-9d8c401a99940099

Operators execute an action the moment they're activated,
which makes them different from tools (which require some sort of input).
Operators can be started from [ui-operator-buttons](controls/buttons/buttons.md#^rst-699859019242f880),
[bpy.types.UIPopupMenu](controls/buttons/menus.md#^rst-1bd820c7e6a36e7a), or [bpy.ops.wm.search_menu](operators.md#^rst-40786cc9bf0e37da).
Examples of operators include adding a new object,
deleting it, or setting its shading to smooth.

## Operator Properties

Section anchor. ^rst-867b2a8e9b47ae78

Most operators have properties that can be adjusted to refine their result.
First run the operator (which will use its default settings),
then adjust the properties in the [bpy.ops.screen.redo_last](undo_redo.md#^rst-aef268894086f8e8) region.

## Modal Operators

Section anchor. ^rst-166699923127b78a

Modal operators exist as a concept in between [Tools](tool_system.md)
and regular operators.
They require some sort of interactive input.

**Table — structured rows**
Table option: :align: left
Table option: :width: 95%
Table option: :widths: 20 80
**Row 1**
**Column 1:**
**Esc**, **RMB**
**Column 2:**
Cancels a modal operator.
**Row 2**
**Column 1:**
**Return**, **LMB**
**Column 2:**
Confirms the action of a modal operator.

### Slider Operators

Section anchor. ^rst-07f5bf5345d91491

Slider operators are used to interactively adjust a percentage value
in the editor's [ui-region-header](window_system/regions.md#^rst-38a552312b7ec333).

You can adjust the percentage by dragging the slider left or right.
This can be made coarser (snapping in 10% increments) by holding **Ctrl**
and more precise by holding **Shift**.
For some sliders, you can toggle "overshoot" with **E**, which lets
you go beyond the 0-100% range.

## Searching for Operators

Section anchor. ^rst-32a7182b8926f64b

Reference anchor: `bpy.ops.wm.search_menu`. ^rst-40786cc9bf0e37da

### Menu Search

Section anchor. ^rst-e4974272207f0113

**UI reference**
:Mode:      All Modes
:Menu:      **Edit → Menu Search**
:Shortcut:  **F3**
The Menu Search pop-up lets you search Blender's interface for a certain
[operator](operators.md) and execute it.
First narrow down the list by typing (part of) the operator's name,
then either click the operator with **LMB**, or navigate to it with
**Down** and **Up** and activate it with **Return**.

Apart from the operator names, the pop-up also shows the menus
where they're located.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_operator-search_pop-up.png).
> Figure option: :align: center
The Menu Search pop-up.

**See also**
The [Spacebar Action](../editors/preferences/keymap.md#^rst-a824ad41a5c149fd)
option in the Preferences.

Reference anchor: `bpy.ops.wm.search_operator`. ^rst-f6bd213212351fe0

### Operator Search

Section anchor. ^rst-0da559ef2ca11747

**UI reference**
:Mode:      All Modes
:Menu:      **Edit → Operator Search**
When [Developer Extras](../editors/preferences/interface.md#^rst-2b58ff2e7ebff4e9) are activated,
the Operator Search can be accessed from the Edit menu in the Topbar.
This menu searches all [Operators](operators.md)
within Blender, even if they are not exposed in a menu.
This is useful for Python developers for testing purposes.
Blender might also include a few advanced operators that are not
exposed in a menu and can only be accessed via this search menu.

**See also**
The [User Preferences](../editors/preferences/interface.md#^rst-fa667ae9ccd9d065)
has an option to change how the search results are scored.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/operators.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/operators.html)
