---
title: "Loop Cut"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/tools/loop.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/tools/loop.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/tools/loop.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `tool-mesh-loop_cut`. ^rst-9c92386f191423f1

# Loop Cut

Section anchor. ^rst-077c1f16d60de14a

**UI reference**
:Mode:      Edit Mode
:Tool:      **Toolbar → Loop Cut**
:Shortcut:  **Ctrl-R**
The *Loop Cut* tool is a modal tool version of the [bpy.ops.mesh.loopcut_slide](../editing/edge/loopcut_slide.md#^rst-fe891f15c05b147a) operator.
This tool splits a loop of faces by inserting new edge loops intersecting the chosen edge.

## Usage

Section anchor. ^rst-2a9908a8c72a97a0

The tool is interactive and has two steps:

1. Pre-Visualizing the Cut

    After the tool is activated, move the cursor over a desired edge.
    The cut to be made is marked with a magenta colored line as you move the mouse over the various edges.
    The to be created edge loop stops at the poles (triangles and n-gons) where the existing face loop terminates.

1. Perform the Cut

    Once the desired location of the new edge loop is found, the edge loop can be created via **LMB**.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_loop_before.png).
Mesh before inserting edge loop.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_loop_preview.png).
Preview of edge loop location.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_loop_placement.png).
Interactive placement of edge loop between adjacent loops.

## Tool Settings

Section anchor. ^rst-d400d748f2472603

**Number of Cuts**
Increases and decreases the number of cuts to create.
These cuts are uniformly distributed in the original face loop,
and you will *not* be able to control their positions.

**Correct UVs**
Corrects the corresponding UV coordinates, if these exist, to avoid image distortions.

## Options

Section anchor. ^rst-183a4f586f1b74e5

After the modal tool is run
the [Loop Cut and Slide Options](../editing/edge/loopcut_slide.md#^rst-4ef818270c4a556f)
are available in the [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/tools/loop.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/tools/loop.html)
