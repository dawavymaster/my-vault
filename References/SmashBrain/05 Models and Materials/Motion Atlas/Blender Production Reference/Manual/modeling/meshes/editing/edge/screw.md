---
title: "Screw"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/edge/screw.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/screw.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/screw.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.screw`. ^rst-9b6cb1f5a25d12ba

# Screw

Section anchor. ^rst-090f6df6746a331e

**UI reference**
:Mode:      Edit Mode
:Menu:      **Edge → Screw**
The *Screw* operator extrudes geometry along a helix. You can use it to create screws, springs,
sea shells and so on.

While it's similar to the [Screw Modifier](../../../modifiers/generate/screw.md),
there are some important differences:

**Table — structured rows**
Table option: :header-rows: 1
**Row 1**
**Column 1:**
Screw operator
**Column 2:**
Screw modifier
**Row 2**
**Column 1:**
Works in world space.
**Column 2:**
Works in object space.
**Row 3**
**Column 1:**
Extrudes only the selected geometry.
**Column 2:**
Extrudes all geometry.
**Row 4**
**Column 1:**
The centerpoint can be specified manually.
**Column 2:**
The centerpoint is always the object's origin.
**Row 5**
**Column 1:**
One revolution is always 360°.
**Column 2:**
The angle can be chosen freely.
**Row 6**
**Column 1:**
The height offset of each revolution is calculated automatically based on the geometry.
**Column 2:**
The height offset must be specified manually.
**Row 7**
**Column 1:**
Each revolution can also have a radial offset away from/towards the central axis
(again determined by the geometry).
**Column 2:**
The radius stays constant.

As described above, the Screw operator automatically determines the height offset and radial
offset to apply after each revolution. It does this by looking for the endpoints of an open profile --
a series of connected edges that don't form a closed loop. The geometry is extruded so that the
profile's top vertex in one revolution will coincide with the bottom vertex in the next.

The most common use case is extruding such an open profile. You're not limited to this, however.
As long as there is one open profile in the selection -- even just a single loose edge --
you can also extrude closed profiles and even geometry with faces.

You can see some examples below.

**Table — structured rows**
**Row 1**
**Column 1:**
Reference anchor: `fig-mesh-screw-wood`. ^rst-0dc41c3b806e7a7b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_screw_example-shell.png).
Wood Screw.

**Column 2:**
Reference anchor: `fig-mesh-screw-spring`. ^rst-1579ec37e63403ad

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_screw_example-spring.png).
Spring.

## Usage

Section anchor. ^rst-d2b0227732647ade

First, make sure you have an open profile in your mesh. If you want to extrude anything else
(such as one or more circles), you should create an open profile next to it.

Once that's done, enter *Edit Mode* and select the geometry you want to extrude,
making sure to include exactly one open profile. If you have fewer or more, the operator will
fail with the error "You have to select a string of connected vertices too."

Make sure the [3D Cursor](../../../../editors/3dview/3d_cursor.md) is at the centerpoint around which you want
the geometry to turn. Also make sure that the vertical axis on your screen matches the direction
of the axis around which it should turn. The most common example is turning around the global Z
axis: for that, you'd place the 3D Cursor at the world origin and switch to an orthographic side view.

Now you're ready to run the operator: open the *Edge* menu (by clicking it in the 3D Viewport's
header or pressing **Ctrl-E**) and click *Screw*.

You can change the number of steps and turns in the
[Adjust Last Operation](../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel.

If you only created an open profile to guide the extrusion (not because you wanted its geometry),
you can select its extruded faces by hovering over one and pressing **L**,
then delete them by pressing **X** or **Delete**.

## Options

Section anchor. ^rst-a54c0bb0ff9713a6

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_screw_interactive-panel.png).
Screw panel (in Edit Mode).

**Steps**
The number of extrusions to be done for each 360° turn.
**Turns**
The number of turns to create.
**Center X, Y, Z**
The world space coordinates of the centerpoint around which to spin the geometry.
Initially this is the location of the 3D Cursor.
**Axis X, Y, Z**
The direction vector around which to spin the geometry.
Initially this is the screen-space vertical axis (so the global Z axis when in a
side view or the global Y axis when in top view). By inverting the *Axis*,
you can flip between going clockwise and counterclockwise.

**Tip**
You can use the [Align View to Active](../../../../editors/3dview/navigate/align.md)
menu item to align the viewport, and thereby the *Axis*, to a certain item
in the scene.

Notice that the *Axis* only determines how the geometry spins "horizontally" around
the centerpoint. It doesn't determine how the geometry moves "vertically."
Instead, the geometry always moves by a distance and direction given by the endpoints
of the open profile, and goes downward in the object's local space.

## Examples

Section anchor. ^rst-627397e1390078c9

### Creating a Spring

Section anchor. ^rst-50af47b2f58963b0

First, let's create a circle to serve as the spring's cross section:

1. Open Blender and delete the default Cube.
1. Add a circle by pressing **Shift-A** and selecting **Mesh → Circle**.
1. Set the *Location X* property of this new object to -3 and its *Rotation X* property to 90°.
1. Enter *Edit Mode* by pressing **Tab**.
1. Switch to the *Front Orthographic* view by pressing **Numpad1**.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_screw_circle-moved-x-3units.png).
Extrusion profile created.

Next, let's create a vertical line to specify the distance between spring loops:

1. Deselect all vertices by clicking on an empty space or pressing **Alt-A**.
1. Click **Ctrl-RMB** twice to create two vertices connected by an edge.
1. Select both vertices and press **S X 0 Return** to ensure they have the same X coordinate.
    (This is necessary to keep the spring's radius constant.)

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_screw_spring-profile-ready.png).
Guide profile created.

Now, we're ready to create the spring:

1. Select both the circle and the line by pressing **A**.
1. Click **Edge → Screw**.
1. Adjust the *Steps* and *Turns* to your liking.
1. Try changing *Axis Z* to -1 and see that this makes the spring turn the other way.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_screw_spring-counterclockwise.png).
Counterclockwise direction.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_screw_spring-clockwise.png).
Flipped to Clockwise direction.

You can get some interesting results by making the *Axis* diagonal (e.g. keeping *Axis Z*
at -1 and setting *Axis X* to 1). Notice that each individual spring loop is inclined by 45°,
but that after each loop, we still go down vertically (in the direction of the guide line).

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_screw_angular-vector-example1.png).
**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_screw_angular-vector-example2.png).
### Creating a Screw Spindle

Section anchor. ^rst-c69ea3e48ca303e8

The Screw operator is perfectly suited for creating helices without any gaps between the turns.

1. Open Blender and enter *Edit Mode* for the default cube.
1. Delete all vertices by pressing **X** or **Delete**.
1. Switch to the *Front Orthographic* view by pressing **Numpad1**.
1. Click **Ctrl-RMB** three times to create a profile like the one below.
1. Select the two vertices closest to the global Z axis and press **S X 0 Return**
    to ensure they have the same X coordinate.
1. Select all three vertices and click **Edge → Screw**.
1. Adjust the *Steps* and *Turns* to your liking.

**Table — structured rows**
**Row 1**
**Column 1:**
Reference anchor: `fig-mesh-screw-spindle`. ^rst-b5e5276dbcd15681

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_screw_perfect-spindle-profile.png).
Profile for a screw spindle.

**Column 2:**
Reference anchor: `fig-mesh-screw-generated-mesh`. ^rst-ea411f44bd8d8c25

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_screw_generated-perfect-spindle.png).
Result after running the Screw operator.

You can also create more interesting shapes, like this spiral "staircase":

**Table: Ramp. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_screw_ramp-like-profile.png).
Profile.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_screw_ramp-like-generated.png).
Generated mesh.

### Creating a Screw Tip

Section anchor. ^rst-5886507b550c65f7

Until now, we've always made sure that the first and last vertex of the profile
have the same X coordinate, thereby keeping the radius of the helix constant.
However, nothing stops you from using different X coordinates and having the helix
shrink/expand along its height.

**Table — structured rows**
**Row 1**
**Column 1:**
Reference anchor: `fig-mesh-screw-start`. ^rst-eb78f8f14c4ee738

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_screw_profile-with-vector-angle.png).
Profile.

**Column 2:**
Reference anchor: `fig-mesh-screw-start-mesh`. ^rst-4852c19da57858e3

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_screw_generated-with-base-vector-angle.png).
Generated.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/screw.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/edge/screw.html)
