---
title: "Tree View"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/templates/tree_view.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/tree_view.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/tree_view.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `ui-tree-view`. ^rst-b663a8f3cd5bcbb1

# Tree View

Section anchor. ^rst-ef103c94f09f8e84

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_templates_tree_view.png).
> Figure option: :align: right
> Figure option: :figwidth: 268px
Example of a Tree View with expanded items.

The Tree View is used to display hierarchical data in a structured,
expandable layout. Unlike the [List View](list_view.md#^rst-30b0b2b861105e66),
items can contain child items that can be expanded or collapsed.

This control is commonly used to organize nested elements such as
node trees, collections, or grouped settings.

## Expand / Collapse

Section anchor. ^rst-2a844d4a708e3a3d

Items that contain children display a disclosure triangle.
Click **LMB** on the triangle to expand or collapse the item.

Expanded items show their child entries indented beneath them.
Collapsed items hide their contents.

## Navigation

Section anchor. ^rst-909f1ffddbfa63c6

Tree Views can be navigated using the keyboard and mouse.

**Mouse Wheel**
Scrolls through the Tree View vertically.

**Page Up **PageUp****
Scrolls up by one page.

**Page Down **PageDown****
Scrolls down by one page.

**Home **Home****
Scrolls to the beginning of the Tree View.

**End **End****
Scrolls to the end of the Tree View.

## Select

Section anchor. ^rst-d3f9a3913f9c383f

Click **LMB** on an item to select it.

Selection behavior may vary depending on the context.
Some Tree Views allow multi-selection.

## Rename

Section anchor. ^rst-779fded26fc3ab87

If supported, items can be renamed by double-clicking them
or by pressing **F2**.

## Hierarchy

Section anchor. ^rst-c55a049a980e469e

Child items are visually indented to reflect their relationship
to parent items.

Depending on the context, items may support:

- Drag-and-drop reordering.
- Moving items between parent entries.
- Reorganizing nested structures.

## Context Menu

Section anchor. ^rst-4a57f6b9473a8441

Right-click (**RMB**) on an item to open a context menu
with operators specific to that entry.

## Filtering and Sorting

Section anchor. ^rst-f952bf0727cbc3b3

Tree Views support filtering and sorting options to help organize and locate items in large hierarchies.

**Search**
Filters item names that match the search string.

**[icon omitted: arrow_leftright]**
Inverts the search results to show items that do not match the search string.

**[icon omitted: sortalpha]**
Sorts items alphabetically.

**[icon omitted: sort_desc]**
Reverses the current sorting order.

## Modification Buttons

Section anchor. ^rst-e8d827f8baddb834

Depending on the context, buttons may appear alongside the Tree View
to add, remove, or reorder items.

These behave similarly to the modification buttons in the
[List View](list_view.md#^rst-30b0b2b861105e66).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/templates/tree_view.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/templates/tree_view.html)
