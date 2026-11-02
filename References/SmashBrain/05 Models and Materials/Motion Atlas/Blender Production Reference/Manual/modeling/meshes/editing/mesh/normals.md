---
title: "Editing Normals"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/normals.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/normals.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/normals.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.normals_tools`. ^rst-0c46a28aae020e90

Reference anchor: `modeling-meshes-editing-normals-editing`. ^rst-29d322d0a9f8b33a

# Editing Normals

Section anchor. ^rst-263edc2e7ffd977d

The *Normals* menu can be accessed as a popover by pressing **Alt-N**.

Most of the operators in this menu work with [custom split normals](../../structure.md#^rst-16b24155fe7ed35b),
which are normal vectors that belong to face corners (not vertices). Selecting these corners can be done in
multiple ways:

- If the [selection mode](../../selecting/introduction.md#^rst-588c32dd7afc976b) is set to *Vertex* or *Edge*, selecting a
vertex or edge also selects the nearest corners of the faces it's part of.
- If the selection mode is *Face*, selecting a face also selects its corners.
- If both the *Vertex* and *Face* modes are enabled, selecting a vertex and then adding a face
will select just the matching face corner.
- Similar to the above, if both the *Edge* and *Face* modes are enabled, selecting an edge and
then adding a face will select just the two matching face corners.

**See also**
- The 3D Viewport [overlay](../../../../editors/3dview/display/overlays.md#^rst-4eff7990bab23a80) for visualizing normals.
- The [Geometry Data](../../properties/custom_data.md) panel of the mesh properties for
clearing custom normals.
- Mesh Data Transfer ([operator](../../../../scene_layout/object/editing/link_transfer/transfer_mesh_data.md)
or [modifier](../../../modifiers/modify/data_transfer.md)) for copying normals from
another mesh.
- The [Normal Edit Modifier](../../../modifiers/normals/normal_edit.md) and the
[Weighted Normal Modifier](../../../modifiers/normals/weighted_normal.md) for calculating or changing normals
based on certain criteria.

Reference anchor: `bpy.ops.mesh.flip_normals`. ^rst-70fbede50d984e81

## Flip

Section anchor. ^rst-e6502a09f4474bae

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Normals → Flip**
Changes the orientation of the selected faces, turning their "front side" into their
"back side" and vice versa. This does not affect custom split normals.

The 3D Viewport's [bpy.types.View3DOverlay.show_face_orientation](../../../../editors/3dview/display/overlays.md#^rst-8a88d7f0abbd520f) overlay is useful for quickly
spotting faces that are oriented the wrong way.

Reference anchor: `bpy.ops.mesh.normals_make_consistent`. ^rst-a465d0d6b3a4ede5

## Recalculate

Section anchor. ^rst-da067cd57e3969c9

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Normals → Recalculate Outside** and
**Mesh → Normals → Recalculate Inside**
- :Shortcut:  **Shift-N** and **Shift-Ctrl-N**

Flips the orientation of the selected faces where necessary, making them all point outward (or inward).
The mesh does not need to be a closed volume for this.

As with [Flip](normals.md#^rst-e6502a09f4474bae), this operation does not affect custom split normals.

Reference anchor: `bpy.ops.mesh.set_normals_from_faces`. ^rst-e9ae3f63bcfa0334

## Set from Faces

Section anchor. ^rst-11db71295c771792

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Normals → Set from Faces**
Sets the custom split normals of each selected vertex to the average normal of its surrounding
selected faces.

**Keep Sharp Edges**
When checked, face corners that are part of a [Sharp](../edge/edge_data.md#^rst-c489de310315e868) edge will
keep their original custom normal.

Reference anchor: `bpy.ops.transform.rotate_normal`. ^rst-e8317fc0a3530246

## Rotate

Section anchor. ^rst-cc5dbd1af936028a

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Normals → Rotate**
:Shortcut:  **R** followed by **N**
Tool for rotating the custom split normals of the selected face corners by moving the mouse.
Click **LMB** to confirm or **RMB** to cancel.

Reference anchor: `bpy.ops.mesh.point_normals`. ^rst-f86540051aab18b4

## Point to Target

Section anchor. ^rst-f24e9199bd8f557b

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Normals → Point to Target**
:Shortcut:  **Alt-L**
Makes the custom split normals of the selected face corners point at a certain target.
After clicking the menu item or pressing the keyboard shortcut, choose the target by
pressing one of the following keys (also shown in the [status bar](../../../../interface/window_system/status_bar.md)):

- **M** for the mouse cursor.
- **L** for the [Pivot Point](../../../../editors/3dview/controls/pivot_point/index.md).
- **O** for the [object origin](../../../../scene_layout/object/origin.md).
- **Ctrl-LMB** for the [3D Cursor](../../../../editors/3dview/3d_cursor.md). This also changes the location of the Cursor.
- **Ctrl-RMB** for a certain vertex, edge, or face. Make sure not to click a space where there's no geometry,
as doing so will [extrude](../vertex/extrude_cursor.md) the selection instead.

In addition, the following options are available:

**Invert **I****
Make the normals point away from the target instead.
**Align **A****
All normals will point in the same direction: from the average position of the selected vertices
to the target.
**Spherize **S****
Interpolate between each normal's original and new orientation. The interpolation value can be set
in the [bpy.ops.screen.redo_last](../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel after confirming the operator.
**Reset **R****
Reset the custom normals to what they were when the operation started.

After configuring the normals, press **LMB** or **Return** to confirm. The above options can
then still be changed in the Adjust Last Operation panel.

Reference anchor: `bpy.ops.mesh.merge_normals`. ^rst-ca86588e18d41f3a

## Merge

Section anchor. ^rst-637c0245c4dd11bc

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Normals → Merge**
Applies [smooth shading](../face/shading.md#^rst-775993929d47486f) to the selected faces and clears the
[Sharp](../edge/edge_data.md#^rst-c489de310315e868) mark for the selected edges. Then, at each selected vertex,
sets the custom normals that are part of a smooth-shaded face to their average orientation.
(Custom normals that are part of a flat-shaded face are left unchanged.)

To average the custom normals regardless of face selection, use the [bpy.ops.mesh.average_normals](normals.md#^rst-9c9febf3505be29f)
operator.

Reference anchor: `bpy.ops.mesh.split_normals`. ^rst-c6a164f6ee1666c8

## Split

Section anchor. ^rst-4981bef37fb4c129

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Normals → Split**
Applies [flat shading](../face/shading.md#^rst-de2d5afa1ee20c74) to the selected faces and marks the selected
edges as [Sharp](../edge/edge_data.md#^rst-c489de310315e868). Then, at each selected vertex, sets each custom normal
that's part of a flat-shaded face to the normal of that face. (Custom normals that are part of a
smooth-shaded face are set to the average of the normals of those faces.)

Reference anchor: `bpy.ops.mesh.average_normals`. ^rst-9c9febf3505be29f

## Average

Section anchor. ^rst-e136e34b43e89d1c

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Normals → Average**
For each selected vertex, divides the connected face corners into groups based on [Sharp](../edge/edge_data.md#^rst-c489de310315e868) edges, then sets the custom normals of the face corners in each group to a certain average.
The [bpy.ops.screen.redo_last](../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel has the following options:

**Type**
- :Custom Normal: Set the custom normals of the face corners in each group to their average.
- :Face Area: Set the custom normals of the face corners in each group to a weighted average of their
face normals. The weights are determined by face area: larger faces have more influence on the final normal.
- :Corner Angle: Like *Face Area*, except the weights are determined by the face corner angles.
**Weight**
If the *Type* is set to *Face Area* or *Corner Angle*, the *Weight* influences which face normals the
averaged normal leans towards. If it's 50, a simple weighted average is used. If it's 100, the averaged normal
is based solely on the faces with the largest area (or corners with the largest angle).
If it's 1, the normal is based solely on the faces with the smallest area (or corners with the smallest angle).
**Threshold**
Tolerance value for treating face areas (or corner angles) as equal.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_normals_average.png).
Averaging the custom normals for two vertices. The top vertex has two groups of faces separated by Sharp edges,
so two separate averages are calculated. The bottom vertex has no Sharp edges, so only one average is calculated.

**See also**
The [Weighted Normal Modifier](../../../modifiers/normals/weighted_normal.md) does this non-destructively.

## Copy Vector

Section anchor. ^rst-05ad6011b44158e7

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Normals → Copy Vector**
Copies a single normal vector to an internal clipboard:

- If a face is selected, its normal is copied.
- If a vertex is selected, its normal is copied, but only if all its custom split normals are the same.
- If a face corner is selected, its custom split normal is copied.

## Paste Vector

Section anchor. ^rst-64dd324ebf4ee2ff

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Normals → Paste Vector**
Pastes the previously copied normal vector onto the selected face corners.
The [bpy.ops.screen.redo_last](../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel has the following option:

**Absolute Coordinates**
When enabled, sets the custom split normals of the selected face corners to the
pasted normal. When disabled, adds the pasted normal as an offset.

Reference anchor: `bpy.ops.mesh.smooth_normals`. ^rst-f176ba09974420a9

## Smooth Vectors

Section anchor. ^rst-05ada994f63898ee

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Normals → Smooth Vectors**
Smooths out the custom normals of each selected vertex by averaging with
the normals at neighboring vertices. The [bpy.ops.screen.redo_last](../../../../interface/undo_redo.md#^rst-aef268894086f8e8)
panel has the following option:

**Factor**
Smoothing strength. Specifically, this is the interpolation value between
the original normals and the averaged ones.

## Reset Vectors

Section anchor. ^rst-145e0d6bc55cb7d4

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Normals → Reset Vectors**
Resets the custom normals of the selected face corners to their default.

Reference anchor: `bpy.ops.mesh.mod_weighted_strength`. ^rst-21327e09322aa3d7

## Select by Face Strength

Section anchor. ^rst-e7f978e7fa4a28a6

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Normals → Select by Face Strength**
Selects the faces that have a specific *Strength* (Weak, Medium, or Strong)
and deselects the others.

This property is used by the [Weighted Normal Modifier](../../../modifiers/normals/weighted_normal.md)
if its *Face Influence* setting is enabled.

## Set Face Strength

Section anchor. ^rst-e8ea88221af7b07a

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Normals → Set Face Strength**
Sets the *Strength* of the selected faces to Weak, Medium, or Strong.
By default, all faces have a strength of Medium.

This property is used by the [Weighted Normal Modifier](../../../modifiers/normals/weighted_normal.md)
if its *Face Influence* setting is enabled.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/normals.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/normals.html)
