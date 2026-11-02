---
title: "Selecting Outliner Items"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/outliner/selecting.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/outliner/selecting.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/outliner/selecting.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Selecting Outliner Items

Section anchor. ^rst-9d1dbc115875580f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_outliner_selecting_example.png).
> Figure option: :align: right
Selected data-blocks with the Cube active.

Selection is done with **LMB** (and/or the [context menu](editing.md#^rst-b42fb71bc6e6bc23))
on the row of a data-block. Single selections will also activate the data-block.
The rows of selected data-blocks are highlighted blue, with the active data-block highlighted in a lighter blue.

Clicking in empty space below the list of data-blocks will deselect all.

**Note**
By default, selecting data-blocks in the Outliner will select the respective objects,
bones, and sequences in the 3D Viewport and Video Sequencer. Selections in the 3D Viewport
and Video Sequencer will be synced to each Outliner. To disable selection syncing, turn off
the toggle in the [filter](interface.md#^rst-49a8e63b1825b5f9) popover.

Children of a data-block can also be selected by clicking the icon that is displayed to
the right of the parent data-block's name.

## Selecting Multiple Data-Blocks

Section anchor. ^rst-ce015214c1368707

Extend the selection one data-block at a time using **Ctrl-LMB**.
Each data-block added to the selection this way will be made the active data-block.

Select a range of elements from the active element using **Shift-LMB**.
To select a range without deselecting the previous selection, use **Shift-Ctrl-LMB**.

Select all children of an item by double clicking the item's icon.

A click and drag from any location in the Outliner other than a name or icon will begin a box selection.
Use **Shift** to add and **Ctrl** to subtract from existing selections with box select.
Box select can also be started with **B**.

To select all items use **A**; **Alt-A** will deselect all items.

The keyboard arrow keys can be used to navigate and select in the Outliner.
Keyboard selection and navigation starts from the active data-block.

**Table — structured rows**
Table option: :widths: 10 90
**Row 1**
**Column 1:**
**Up**
**Column 2:**
Select the previous element in the list.
**Row 2**
**Column 1:**
**Down**
**Column 2:**
Select the next element in the list.
**Row 3**
**Column 1:**
**Shift-Up**
**Column 2:**
Select the previous element without deselecting.
**Row 4**
**Column 1:**
**Shift-Down**
**Column 2:**
Select the next element without deselecting.
**Row 5**
**Column 1:**
**Left**
**Column 2:**
Close the data-block or select the parent.
**Row 6**
**Column 1:**
**Right**
**Column 2:**
Open the data-block to view children or select the first child.
**Row 7**
**Column 1:**
**Shift-Left**
**Column 2:**
Close this and all child data-blocks.
**Row 8**
**Column 1:**
**Shift-Right**
**Column 2:**
Open this and all child data-blocks.

Reference anchor: `editors-outliner-properties-sync`. ^rst-b0ae6fc1a0d1b9d0

## Properties Editor Sync

Section anchor. ^rst-5eecb56e3ea40f17

When clicking the icon (not the name) of an item in the Outliner, the [Properties Editor](../properties_editor.md)
editor will automatically switch to the relevant tab. This feature can be disabled using
the Properties editor's [Sync with Outliner](../properties_editor.md#^rst-2158f6c46ffc1143) option.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/outliner/selecting.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/outliner/selecting.html)
