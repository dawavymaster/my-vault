---
title: "Knife Topology Tool"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/knife_topology_tool.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/knife_topology_tool.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/knife_topology_tool.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.knife`. ^rst-9251660e5880cb7c

Reference anchor: `tool-mesh-knife`. ^rst-ef4c776316024d0f

# Knife Topology Tool

Section anchor. ^rst-de510383821974bd

**UI reference**
:Mode:      Edit Mode
:Tool:      **Toolbar → Knife**
:Menu:      **Mesh → Knife Topology Tool**
:Shortcut:  **K**
The Knife tool allows to interactively "cut through" faces,
subdividing them and creating a chain of new edges along the way.

## Usage

Section anchor. ^rst-3b8468215dad701b

First, select the tool in the Toolbar or press **K**. The cursor
will change into a scalpel to indicate it's active.

Click **LMB** at the place where you want to start cutting.
This can be anywhere: on an existing vertex, edge, or face,
or even outside of the mesh.

Move your mouse to the next location. You'll see a yellow line indicating
the new edges that will be created, and aqua dots indicating the new
vertices. Click **LMB** to confirm and start on the next cutting segment.

Once you're done, press **Spacebar** or **Return** to apply the cuts.
Alternatively, press **Esc** to cancel.

**Hint**
By using [3dview-multi-object-mode](../../../../editors/3dview/modes.md#^rst-0ddcfe7539cf1302), you can cut multiple objects
at the same time.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_knife_line-before.png).
Mesh before knife cut.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_knife_line-active.png).
Knife cut active.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_knife_line-after.png).
After applying knife cut.

## Tool Settings

Section anchor. ^rst-0b29f0204f1ed9b4

These settings are only available when using the tool from the Toolbar
(not when pressing **K**). They can be found in the *Tool* tab of the
[Properties Editor](../../../../editors/properties_editor.md) editor and of the Sidebar.

**Occlude Geometry**
Only cut geometry visible on screen. By disabling this, you can cut all the way
through the mesh, including faces that are on the backside or behind others.

**Only Selected**
Only cut through selected geometry. You can press **Shift-K** instead of
**K** to start cutting with this option enabled.

**X-Ray**
Show the cutting path even if it's occluded by geometry.

**Measurements**
The measurements to show along the cutting path: distances, angles, or both.

**Table — structured rows**
Table option: :widths: 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_knife-measurement-distance.png).
Only distances.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_knife-measurement-angles.png).
Only angles.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_knife-measurement-both.png).
Both distances and angles.

**Angle Snapping**
Whether to constrain the cutting lines to multiples of the *Snap Increment* angle.

- :None: No snapping.
- :Screen: Snap in screen space (the viewing plane).
- :Relative: Snap in a plane on the geometry, relative to an adjacent edge or cutting line.

**Table — structured rows**
Table option: :widths: 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_knife_angle-before.png).
Relative snapping at 90°. Blender highlights the reference edge in red
and shows the snapping direction in white.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_knife_angle-after.png).
Doing a few more cuts and applying.

**Snap Increment**
The angle to use for *Angle Snapping*.

## Controls

Section anchor. ^rst-abc70843fc365a5c

These keyboard shortcuts are shown in the
[status bar](../../../../interface/window_system/status_bar.md) while cutting.
They're available both when using the tool from the Toolbar and when pressing **K**.

**Cut **LMB****
You can either click to add a new cutting line, or drag to create cutting lines
as you move the mouse over edges.

**Close Loop - Double-click **LMB****
Adds a cutting point at the cursor (just like when single-clicking) and then connects
it to the first point in the current path, closing the loop.

**Stop **RMB****
Completes the current cutting path and begins a new one. The cursor will snap to previously
defined cuts.

**Table — structured rows**
Table option: :widths: 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_knife_multiple-before.png).
After defining the horizontal cut, press **RMB** and define
the vertical one.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_knife_multiple-after.png).
Result after applying.

**Confirm **Spacebar** or **Return****
Confirms the cut, turning the cutting paths into edges.

**Cancel **Esc****
Cancels the cut.

**Undo **Ctrl-Z****
Undoes the previous cutting line (or, if you dragged the mouse before, all the cutting
lines created during that drag).

**Midpoint Snap **Shift****
Hold to snap the cursor to the center of edges.

**Ignore Snap **Ctrl****
Hold to temporarily stop the cursor from snapping to existing vertices, edges,
and cutting lines.

**Cut Through **C****
Also cut through occluded faces, instead of only the visible ones.
This is linked to (and the opposite of) the *Occlude Geometry* setting above.

**Axis **X**, **Y**, or **Z****
Constrains the current cutting line to a global axis. Press a second time to use the
object's local axis, and a third time to disable the constraint again.

**Measure **S****
Cycles between measurements to show: distances, angles, or both.

**X-Ray **V****
Toggles whether to display cuts occluded by geometry.

**Angle Constraint **A****
Constrains cutting lines to multiples of the *Snap Increment* angle. This angle
can be specified in the Tool Settings before cutting (see above) or typed
while cutting with *Angle Constraint* active.

By default, the snapping is done in the *Screen* plane. Press **A**
a second time to snap in planes on the geometry, *Relative* to an automatically
chosen edge or cutting line. You can press **R** to select a different reference line.

Press **A** a third time to disable the snapping again.

## Known Limitations

Section anchor. ^rst-14429c11ef5e2913

### Duplicate Vertices

Section anchor. ^rst-87007d40e033a9c1

If a cut creates duplicate vertices, this is often caused by the clipping range
being too large. Try increasing the [Clip Start](../../../../editors/3dview/sidebar.md#^rst-00c2369efa58345b)
to avoid this problem.
Also see [Depth Troubleshooting](../../../../troubleshooting/3d_view.md#^rst-45273419e5a3687d) for details.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/knife_topology_tool.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/knife_topology_tool.html)
