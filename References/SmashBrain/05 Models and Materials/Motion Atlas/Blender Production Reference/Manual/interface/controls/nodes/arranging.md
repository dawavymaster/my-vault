---
title: "Arranging Nodes"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/nodes/arranging.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/arranging.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/arranging.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Arranging Nodes

Section anchor. ^rst-a8156a247b951b5c

## Snapping

Section anchor. ^rst-cd95ee99e6e5bdb5

Reference anchor: `bpy.types.ToolSettings.use_snap_node`. ^rst-14f501d6dbecb568

Snapping aligns the position and size of nodes to the background grid.
This feature allows nodes to snap to a grid, ensuring that node layouts remain clean and visually aligned.
Snapping can be toggling the snap icon ([icon omitted: snap_off]/[icon omitted: snap_on]) in the editor's headers
or toggled temporarily while [transforming](editing.md#^rst-a3bbe2af49a639cf) nodes by holding **Ctrl**.

Reference anchor: `editors-nodes-usage-auto-offset`. ^rst-b32bce950cf3e310

## Auto-Offset

Section anchor. ^rst-e1bd56afd9f5df63

When you drop a node with at least one input and one output socket onto an existing connection between two nodes,
*Auto-offset* will, depending on the direction setting, automatically move the left or right node away to make room
for the new node.
*Auto-offset* is a feature that helps organizing node layouts interactively without interrupting the user workflow.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_nodes_arranging_auto-offset.png).
Auto-offset is enabled by default,
but it can be disabled in the [Preferences](../../../editors/preferences/editing.md#^rst-4f8a18665e5b89be).

You can toggle the offset direction while you are moving the node by pressing **T**.

The offset margin can be changed using the *Auto-offset Margin*
setting in the Editing section of the Preferences.

**Example Video**
:class: seealso
[Auto-Offset. A workflow enhancement for Blender's node editors ](https://vimeo.com/135125839).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/arranging.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/nodes/arranging.html)
