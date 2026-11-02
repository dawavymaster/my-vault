---
title: "Select More/Less"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/selecting/more_less.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/more_less.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/more_less.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Select More/Less

Section anchor. ^rst-71f12eb7b9ea796b

## Select More

Section anchor. ^rst-71d0a662505fea99

Reference anchor: `bpy.ops.mesh.select_more`. ^rst-7e3c6d0e3b3010fa

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select More/Less → More**
:Shortcut:  **Ctrl-NumpadPlus**
Grows the selection to include the elements at its border.
Specifically, this adds the neighbors of the currently selected elements,
with the type of those neighbors (vertices, edges, or faces) depending on the
[Selection Mode](introduction.md).

### Options

Section anchor. ^rst-6aca557fe83e5ca7

**Face Step**
Add whole neighboring faces even if they only share a single vertex.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_more-less_example.png).
From left to right: initial selection -- Select More -- Face Step enabled

Reference anchor: `bpy.ops.mesh.select_less`. ^rst-180d816ff47a2928

## Select Less

Section anchor. ^rst-e8b974c705379d7c

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select More/Less → Less**
:Shortcut:  **Ctrl-NumpadMinus**
Shrinks the selection to exclude the elements at its border.
Specifically, this deselects elements that have any unselected neighbors,
with the type of those neighbors (vertices, edges, or faces) depending on the
[Selection Mode](introduction.md).

### Options

Section anchor. ^rst-d458d0bf6e123b8d

**Face Step**
Deselect elements that share a vertex with an unselected face.

Reference anchor: `bpy.ops.mesh.select_next_item`. ^rst-c76f91a1e55c87b9

## Select Next Active

Section anchor. ^rst-064198c8d8f4710f

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select More/Less → Next Active**
:Shortcut:  **Shift-Ctrl-NumpadPlus**
Selects the element that "logically follows" the two most recently selected ones.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_more-less_select-active-1.png).
> Figure option: :width: 200px
Initial selection.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_more-less_select-active-2.png).
> Figure option: :width: 200px
Using Next Active once.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_more-less_select-active-3.png).
> Figure option: :width: 200px
Using Next Active twice.

Reference anchor: `bpy.ops.mesh.select_prev_item`. ^rst-1084a7f1cdfdd33f

## Select Previous Active

Section anchor. ^rst-94fc141abe15a0ad

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select More/Less → Previous Active**
:Shortcut:  **Shift-Ctrl-NumpadMinus**
Deselects the last selected element and makes the next-to-last one active again.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/more_less.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/selecting/more_less.html)
