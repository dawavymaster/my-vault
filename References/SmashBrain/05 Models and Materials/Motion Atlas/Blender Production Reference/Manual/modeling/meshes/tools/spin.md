---
title: "Spin"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/tools/spin.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/tools/spin.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/tools/spin.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.spin`. ^rst-3998c5d0d66df332

Reference anchor: `tool-mesh-spin`. ^rst-c0bd4dada93c142b

# Spin

Section anchor. ^rst-ac3e1cc79cc66728

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Extrude → Spin**
:Tool:      **Toolbar → Spin**
The *Spin* tool extrudes (or duplicates it if the selection is manifold) the selected elements,
rotating around a specific point and axis.

Use the tool to create the sort of objects that you would produce on a lathe
(this tool is often called "lathe" tool or "sweep" tool in the literature, for this reason).
In fact, it does a sort of circular extrusion of your selected elements,
centered on the 3D cursor, and around the axis perpendicular to the working view...

- The point of view will determine around which axis the extrusion spins...
- The position of the 3D cursor will be the center of the rotation.

## Tool Settings

Section anchor. ^rst-e343708d26945a1a

**Steps**
Specifies how many copies will be extruded along the "sweep".
**Use Duplicates**
When enabled, will keep the original selected elements as separated islands in the mesh
(i.e. unlinked to the result of the spin extrusion).
**Axis**
Specifies the axis to use as the pivot of the spin operation.

## Options

Section anchor. ^rst-79f5eb994047c051

**Steps**
Specifies how many copies will be extruded along the "sweep".
**Angle**
Specifies the angle "swept" by this tool, in degrees (e.g. set it to 180 for half a turn).
**Auto Merge**
Automatically merges the first and last duplicates,
if they make a full revolution which results in overlapping geometry.
**Flip Normals**
Reverses the [Normal's](../../../glossary/index.md#^rst-26d54bb961ac832a) direction for any resulting geometry.
**Center X, Y, Z**
Specifies the center of the spin. By default it uses the cursor position.
**Axis X, Y, Z**
Specify the spin axis as a vector. By default it uses the view axis (viewport).

## Example

Section anchor. ^rst-5cf23ce4e48bc887

Reference anchor: `fig-mesh-spin-glass`. ^rst-767c16d01708a735

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_spin_glass-profile.png).
> Figure option: :width: 300px
Glass profile.

First, create a mesh representing the profile of your object.
If you are modeling a hollow object, it is a good idea to thicken the outline.
Fig. [fig-mesh-spin-glass](spin.md#^rst-767c16d01708a735) shows the profile for a wine glass we will model as a demonstration.

We will be rotating the object around the cursor in the top view,
so switch to the top view with **Numpad7**.

Reference anchor: `fig-mesh-spin-glass-top`. ^rst-46cc6a8374433a10

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_spin_glass-profile-before.png).
> Figure option: :width: 300px
Glass profile, top view in Edit Mode, just before spinning.

Place the cursor along the center of the profile by entering Edit Mode
and selecting one of the vertices along the center, and snapping the 3D cursor to
that location with **Mesh → Snap → Cursor to Selection**.
(Fig. [fig-mesh-spin-glass-top](spin.md#^rst-46cc6a8374433a10)) shows the wine glass profile from
top view, with the cursor correctly positioned.

Select all the vertices with **A** and select the *Spin* tool from the Toolbar
and use the Gizmo to spin the vertices. Fig. [fig-mesh-spin-profile](spin.md#^rst-68f849bdcc798b3e) shows the result of a successful spin.

### Angle

Section anchor. ^rst-12cff7a83fd918cd

Reference anchor: `fig-mesh-spin-profile`. ^rst-68f849bdcc798b3e

**Table: Spun profile. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_spin_spun-profile360.png).
> Figure option: :width: 320px
Spun profile using an angle of 360.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_spin_spun-profile120.png).
> Figure option: :width: 320px
Spun profile using an angle of 120.

### Duplicate

Section anchor. ^rst-2fa3545cf2a8c9af

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_spin_result.png).
> Figure option: :width: 320px
Result of spin operation.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_spin_dubli.png).
> Figure option: :width: 320px
Result of *Duplicate* enabled.

### Merge Duplicates

Section anchor. ^rst-25947d7150782b9b

Reference anchor: `fig-mesh-screw-duplicate`. ^rst-9386b935af59f6ec

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_spin_dublicate-vertices.png).
> Figure option: :width: 300px
Duplicate vertices.

The spin operation leaves duplicate vertices along the profile.
You can select all vertices at the seam with Box select **B**
(shown in Fig. [fig-mesh-screw-duplicate](spin.md#^rst-9386b935af59f6ec)) and perform a *Merge by Distance* operation.

Notice the selected vertex count before and after the *Merge by Distance* operation
`Vertex count after removing doubles`. If all goes well, the final vertex count
(38 in this example) should match the number of the original profile noted in
**Mesh data → Vertex and face numbers**.
If not, some vertices were missed and you will need to weld them manually.
Or, worse, too many vertices will have been merged.

**Note: Merging Two Vertices into One**
To merge (weld) two vertices together, select both of them by **Shift-LMB**
clicking on them. Press **S** to start scaling and hold down **Ctrl**
while scaling to scale the points down to 0 units in the X, Y and Z axis. **LMB**
to complete the scaling operation and click **Mesh → Merge → By Distance**
to merge the vertices. Alternatively, you can use **Context Menu → Merge Vertices** (or **M**).
Then, in the new pop-up menu, choose to merge *By Distance*.

### Recalculate Normals

Section anchor. ^rst-19f4291ad3fb049f

All that remains now is to recalculate the normals to the outside by selecting all vertices,
pressing **Alt-N** and validating *Recalculate Normals Outside* in the pop-up menu.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/tools/spin.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/tools/spin.html)
