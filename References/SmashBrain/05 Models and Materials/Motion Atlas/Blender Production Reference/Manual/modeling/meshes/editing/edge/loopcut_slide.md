---
title: "Loop Cut and Slide"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/edge/loopcut_slide.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/loopcut_slide.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/loopcut_slide.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.loopcut_slide`. ^rst-fe891f15c05b147a

# Loop Cut and Slide

Section anchor. ^rst-405ffedf9665e422

**UI reference**
:Mode:      Edit Mode
:Menu:      **Edge → Loop Cut and Slide**
:Shortcut:  **Ctrl-R**
*Loop Cut and Slide* splits a loop of faces into two or more parallel loops.
The new edges are created in the middle by default, but you can also slide them closer to a side.

## Usage

Section anchor. ^rst-2a9908a8c72a97a0

The tool is interactive and has two steps:

1. Choose the face loop to cut

    After activating the tool, move the cursor over an edge through which the cut should pass
    (that is, an edge that's perpendicular to the cutting direction). Blender shows a yellow line
    previewing the cut that will be made. Click **LMB** to confirm and move to the next step,
    or **RMB** to abort.

1. Slide the new edge loop(s)

    You can now move the mouse to change the position of the new edge loop.
    Click **LMB** to create the cut at the chosen location,
    or **RMB** to create it at the center.

**Table — structured rows**
Table option: :widths: 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_loop_before.png).
> Figure option: :width: 240px
Mesh before inserting edge loop.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_loop_preview.png).
> Figure option: :width: 240px
Choosing the face loop.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_loop_placement.png).
> Figure option: :width: 240px
Sliding the new edge loop.

**See also**
The [tool-mesh-edge_slide](edge_slide.md#^rst-08954dda77862d85) tool for sliding existing edge loops.

Reference anchor: `modeling-meshes-editing-edge-loopcut-slide-options`. ^rst-4ef818270c4a556f

## Options

Section anchor. ^rst-956900fa59f3e935

These options are available while the tool is in use, and later in
the [bpy.ops.screen.redo_last](../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel.

**Number of Cuts **Wheel****
During the first step, you can change the number of cuts to create by
scrolling **Wheel**, typing a number, or pressing **PageUp**/**PageDown**.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_loopcut-slide_multicut.png).
Preview of multiple edge loops.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_loopcut-slide_multicut-after.png).
Result of using multiple cuts.

**Smoothness**
How much to offset the newly created edges along their normals to maintain surface curvature.
You can change this in the first step using **Alt-Wheel**, but because the smoothness
isn't previewed at that stage, it's typically better to change it afterwards in the
*Adjust Last Operation* panel.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_loopcut-slide_unsmooth.png).
Added edge loop without smoothing.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_loopcut-slide_smooth.png).
Same edge loop, but with smoothing value.

**Falloff**
Falloff type for *Smoothness*. Changes the shape of the profile.

**Factor**
Position of the edge loop relative to the surrounding ones.

**Even **E****
Makes the new edge loop have an even distance to an existing adjacent one
(instead of a distance that's proportional to the length of each
perpendicular edge it crosses). You can press **E** during the second
step to toggle it.

**Flipped **F****
Keep an *Even* distance to the other adjacent edge. You can press **F**
during the second step to toggle it.

**Table — structured rows**
Table option: :widths: 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_loopcut-slide_uneven.png).
Cut with *Even* disabled.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_loopcut-slide_even.png).
Cut with *Even* enabled. The red dot shows the side to which an even
distance is kept.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_loopcut-slide_even_flipped.png).
Cut with *Even* and *Flipped* enabled.

**Clamp **C****
When unchecked, the new edge loop can go outside the face loop's boundary edges.
You can press **C** or hold **Alt** during the second step to toggle it.

**Mirror Editing**
When checked, sliding the newly created edges will also slide any existing edges
on the other side of the mesh. [Mesh Symmetry](../../tools/tool_settings.md#^rst-74290481f9ca7bb2)
needs to be enabled for this to work.

**Correct UVs**
When unchecked, the faces in the [UV map](../../../../editors/uv/introduction.md) will be split
uniformly even if the cut was placed off-center on the 3D mesh.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/loopcut_slide.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/edge/loopcut_slide.html)
