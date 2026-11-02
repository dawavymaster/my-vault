---
title: "Control Points"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/surfaces/editing/control_points.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/editing/control_points.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/editing/control_points.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Control Points

Section anchor. ^rst-05616003116652fe

## Extrude Curve and Move

Section anchor. ^rst-fcc652cd09c89fab

**UI reference**
:Mode:      Edit Mode
:Menu:      **Control Points → Extrude Curve and Move**
:Shortcut:  **E**
Extruding is the main way of adding new control points to a surface. It's not possible
to do this directly as would be the case with Curves.

Start by selecting a complete border of the surface grid. Then press **E** to duplicate
the control points, and move the mouse to bring them to the desired position.
Finally, click **LMB** to confirm. (Alternatively, click **RMB** or press **Esc**
to cancel the move and keep the new control points at their original position.)

### Example

Section anchor. ^rst-c72b37df559d3189

First, we select a border control point and expand the selection to the complete row
using [bpy.ops.curve.select_row](../selecting.md#^rst-be35847c513a1266).

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_surfaces_editing_control-points_selecting-point.png).
Selecting control point

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_surfaces_editing_control-points_selecting-row.png).
Selecting remaining control points in the row

Then, we extrude a few times:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_surfaces_editing_control-points_extruding.png).
Control points extruded twice

## Make Segment

Section anchor. ^rst-efc6bb19d5b3d982

**UI reference**
:Mode:      Edit Mode
:Menu:      **Control Points → Make Segment**
:Shortcut:  **F**
While this operator sounds like it creates a single segment (grid line) between two control points,
it's really more similar to [bpy.ops.mesh.bridge_edge_loops](../../meshes/editing/edge/bridge_edge_loops.md#^rst-4b2900d81c695ab6) for meshes: it bridges the gap
between two disjoint surfaces by creating as many new segments as necessary. Simply select a border
row (or column) in each surface, then press **F** to connect those borders.

Note that the two surfaces need to be part of the same Surface object. If you have two separate
objects, these first need to be combined into one using [Join](../../../scene_layout/object/editing/join.md).
Also, the borders to connect must have the same number of control points.

### Example

Section anchor. ^rst-fae60fbe5689d941

The images below show bridging of two "surfaces" consisting of just a curve, but it's also possible to
connect sheets.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_surfaces_editing_control-points_joining-ready.png).
Before bridging.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_surfaces_editing_control-points_joining-complete.png).
After bridging.

## Smooth

Section anchor. ^rst-9450dc7a70457522

**UI reference**
:Mode:      Edit Mode
:Menu:      **Control Points → Smooth**
Moves the selected control points to give the surface a smoother appearance.

## Hooks

Section anchor. ^rst-e3f7080ef26aaea5

**UI reference**
:Mode:      Edit Mode
:Menu:      **Control Points → Hooks**
:Shortcut:  **Ctrl-H**
Adds a [Hook Modifier](../../modifiers/deform/hooks.md) that makes the selected control points
follow a particular object or bone.

## Make Vertex Parent

Section anchor. ^rst-c4d2f9a5c239e4eb

**UI reference**
:Mode:      Edit Mode
:Menu:      **Control Points → Make Vertex Parent**
:Shortcut:  **Ctrl-P**
Creates a [parent-child relationship](../../../scene_layout/object/editing/parent.md#^rst-1c5c42f0f0c1ff0a) that makes a particular object
follow the selected control point(s).

While in Edit Mode, select another object by either clicking it with **Ctrl-LMB** in the
3D Viewport or by selecting it the [Outliner](../../../editors/outliner/introduction.md).
Then, select one or three control points of the surface and press **Ctrl-P**.
Parenting an object to three control points will make it follow their averaged position.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/editing/control_points.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/surfaces/editing/control_points.html)
