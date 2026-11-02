---
title: "Frame Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/nodes/types/layout/frame.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/layout/frame.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/layout/frame.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `bpy.types.NodeFrame`. ^rst-a41097c8e3bab07c

# Frame Node

Section anchor. ^rst-79aac34973cabdcc

The *Frame* node is used to organize and group other nodes within the editor.
It helps manage complex node trees by visually grouping related nodes together.

Frames are particularly useful when the setup is too large to view easily at once,
or when you want to separate logical sections of a node tree without creating a reusable Node Group.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_nodes_frame_example.png).
> Figure option: :alt: Example of a Frame node.
Example of a Frame node used to organize nodes.

## Usage

Section anchor. ^rst-3b8468215dad701b

- Nodes can be added to a frame by dragging them inside it.
- Moving the frame also moves all contained nodes.
- Frames can be resized by dragging the corners or edges.
- The frame can display a custom label, useful for naming sections of your node setup.

## Properties

Section anchor. ^rst-80ddd3af6ce5dede

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_nodes_frame_properties.png).
> Figure option: :align: right
**Label Size**
Font size of the label. For example, for subordinate frames to have smaller titles.
**Shrink**
Once a node is placed in the Frame, the Frame shrinks around it so as to remove wasted space.
At this point it is no longer possible to select the edge of the Frame to resize it, instead resizing occurs
automatically when nodes within the Frame are rearranged.
This behavior can be changed by disabling this option.
**Text**
When you need to display more comprehensive text, frame nodes can display the contents of a text data-block.
This is read-only, so you will need to use the *Text Editor* to modify the contents.

## Editing

Section anchor. ^rst-7c8ec0b0ae4fd099

Reference anchor: `bpy.ops.node.join`. ^rst-5c272adc733440eb

### Join in New Frame

Section anchor. ^rst-e7ac6641e6c2d4b2

**UI reference**
:Menu:      **Node → Join in new Frame**
:Shortcut:  **F**
Creates a new *Frame* node around the selected nodes.

Reference anchor: `bpy.ops.node.join_named`. ^rst-fee64716453dc43a

When called using the shortcut **F**, a popup appears allowing you to assign a custom
[Label](../../node_editors.md#^rst-fbd220c35505e749) to the new frame node.
This label is shown as the title of the frame and can be used to describe its contents.

Reference anchor: `bpy.ops.node.parent_set`. ^rst-88bf9a688995280f

### Add to Frame

Section anchor. ^rst-49496103154e5348

**UI reference**
:Shortcut:  **Ctrl-P**
Once a frame node is placed, nodes can be added by dropping them onto the frame or
by selecting the node(s) then the frame and using **Ctrl-P**.
This can be thought of as Parenting the selection to the frame.

Reference anchor: `bpy.ops.node.detach`. ^rst-d93b1437c06454a8

### Remove from Frame

Section anchor. ^rst-42e337128707d4c8

**UI reference**
:Menu:      **Node → Remove from Frame**
:Shortcut:  **Alt-P**
To remove nodes from a frame, select and use **Alt-P**.
This can be thought of as unparenting the selection from the frame.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/types/layout/frame.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/nodes/types/layout/frame.html)
