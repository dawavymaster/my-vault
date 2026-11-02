---
title: "List View"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/templates/list_view.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/list_view.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/list_view.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `ui-list-view`. ^rst-30b0b2b861105e66

# List View

Section anchor. ^rst-d3e66b34f886c285

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_list-presets_view-filter.png).
> Figure option: :align: right
> Figure option: :figwidth: 268px
List view with expanded Filtering Options panel.

This control is useful for managing lists of items.
In addition to the main list, there is a Filtering panel on the bottom
(hidden by default) and modification buttons on the right.

**Select**
To select an item, click **LMB** on it.
**Rename**
By double-clicking on an item, you can edit its name via a text field.
This can also be achieved by clicking it with **Ctrl-LMB**.
**Resize**
The list view can be resized to show more or fewer items.
Hover the mouse over the handle (::::), then click and drag to expand or shrink the list.

Reference anchor: `bpy.ops.ui.list_start_filter`. ^rst-f5f5a171ddb933d1

**Filter**
Click the *Show filtering options* button (triangle on bottom left) to show or hide the filter option panel.

**Search **Ctrl-F****
Filters the list to only show items containing a certain term.
**[icon omitted: arrow_leftright] Invert**
Toggle between including items that match the search term and those that do not contain the search term.

**Sort by Name**
This button switches between alphabetical and non-alphabetical ordering.
**Reverse**
Sort objects in ascending or descending order. This also applies to alphabetical sorting, if selected.

On the right of the list view are list modification buttons:

**[icon omitted: add] (Add)**
Adds a new item.
**[icon omitted: remove] (Remove)**
Removes the selected item.
**[icon omitted: downarrow_hlt] (Specials)**
A menu with operators to edit list entries.
**[icon omitted: tria_up] / [icon omitted: tria_down] Move**
Moves the selected item up/down one position.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/list_view.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/templates/list_view.html)
