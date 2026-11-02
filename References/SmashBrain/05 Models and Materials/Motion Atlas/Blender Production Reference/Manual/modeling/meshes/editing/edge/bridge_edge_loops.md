---
title: "Bridge Edge Loops"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/edge/bridge_edge_loops.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/bridge_edge_loops.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/bridge_edge_loops.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.bridge_edge_loops`. ^rst-4b2900d81c695ab6

Reference anchor: `modeling-meshes-editing-bridge-edge-loops`. ^rst-cfce1e7f98cd3f56

# Bridge Edge Loops

Section anchor. ^rst-75d1bf6fcd73b812

**UI reference**
:Mode:      Edit Mode
:Menu:      **Edge → Bridge Edge Loops**
Deletes any selected faces, then creates new faces between two or more selected edge loops.

**Note**
In Blender terminology, an *edge loop* is any chain of connected edges --
it doesn't have to be a closed loop. See [bpy.ops.mesh.loop_select](../../selecting/loops.md#^rst-8ad77bd18a28d270).

## Options

Section anchor. ^rst-44d340da7e05782a

**Connect Loops**
**Open Loop**
The last edge loop is not connected back to the first.
**Closed Loop**
The last edge loop is connected back to the first.
**Loop Pairs**
The first edge loop is connected to the second, the third to the fourth, and so on.
**Merge**
Instead of creating faces, merges all the edge loops (or each pair of edge loops if *Loop Pairs*
is selected) into a single edge loop.
**Merge Factor**
When set to 0, the loops are merged into the first loop. When set to 1, they're merged into the last.
Other values result in interpolation.
**Twist**
Offsets the choice of target vertex which each source vertex is connected to.
This makes the generated tube twist along its axis.
**Number of Cuts**
The number of intermediate edge loops to create between each pair of existing edge loops.
**Interpolation**
How to calculate the new edge loops when *Number of Cuts* is greater than zero.

**Linear**
Create the new edge loops in a straight line.
**Blend Path**
Create the new edge loops along a Bézier spline, disregarding any neighboring surfaces.
**Blend Surface**
Create the new edge loop vertices along Bézier splines, taking into account the normals
of neighboring surfaces.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bridge-edge-loops_interpolation-before.png).
Before bridging

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bridge-edge-loops_interpolation-linear.png).
Linear

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bridge-edge-loops_interpolation-blend-path.png).
Blend Path

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bridge-edge-loops_interpolation-blend-surface.png).
Blend Surface

**Smoothness**
Smoothness factor for the *Blend Path* and *Blend Surface* interpolations. A value of 1 uses full
Bézier splines, while a value of 0 is essentially the same as using *Linear*.
**Profile Factor**
Strength factor for the *Profile Shape*. A negative value will shrink each tube segment in the middle,
while a positive value will inflate it.
**Profile Shape**
How to vary the thickness of each tube segment from one original edge loop to the next.
See the [Proportional Editing](../../../../editors/3dview/controls/proportional_editing.md#^rst-337a9439ad3edb6e) page
for a description of each option.

## Examples

Section anchor. ^rst-c1592d658fdfcc61

Bridging two edge loops with the same number of vertices:

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bridge-edge-loops_simple-before.png).
> Figure option: :width: 320px
Input.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bridge-edge-loops_simple-after.png).
> Figure option: :width: 320px
Bridge result.

Bridging edge loops with different numbers of vertices:

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bridge-edge-loops_uneven-before.png).
> Figure option: :width: 320px
Input.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bridge-edge-loops_uneven-after.png).
> Figure option: :width: 320px
Bridge result.

Cutting holes in surfaces and connecting them:

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bridge-edge-loops_faces-before.png).
> Figure option: :width: 320px
Input.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bridge-edge-loops_faces-after.png).
> Figure option: :width: 320px
Bridge result.

Connecting a series of loops in one go:

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bridge-edge-loops_multi-before.png).
> Figure option: :width: 320px
Input.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bridge-edge-loops_multi-after.png).
> Figure option: :width: 320px
Bridge result.

Using *Blend Surface* interpolation to connect textured surfaces:

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bridge-edge-loops_advanced-before.png).
> Figure option: :width: 320px
Input.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_bridge-edge-loops_advanced-after.png).
> Figure option: :width: 320px
Bridge result.

**See also**
[Grid Fill](../face/grid_fill.md)

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/bridge_edge_loops.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/edge/bridge_edge_loops.html)
