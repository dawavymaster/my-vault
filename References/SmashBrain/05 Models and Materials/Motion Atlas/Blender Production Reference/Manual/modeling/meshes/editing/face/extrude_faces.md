---
title: "Extrude Faces"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/face/extrude_faces.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/extrude_faces.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/extrude_faces.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.view3d.edit_mesh_extrude_individual_move`. ^rst-d4eb6ae21180ec8c

Reference anchor: `bpy.ops.view3d.edit_mesh_extrude_move_normal`. ^rst-5a2afe65a35cfab4

# Extrude Faces

Section anchor. ^rst-693a2949360bce71

**UI reference**
:Mode:      Edit Mode
:Menu:      **Face → Extrude Faces**,
**Mesh → Extrude → Extrude Faces**
- :Shortcut:  **E**

This tool creates new faces around the border of the selected faces,
then allows moving the selected faces along an axis using the mouse.
The result is an extrusion: a square gets turned into a box, a disc
into a cylinder, and so on. This is used very often in modeling and can
serve to add limbs to characters, branches to trees, and so on.

Once the faces are in place, press **LMB** or **Return** to confirm.
Pressing **RMB** or **Esc** will cancel the move and leave the selected faces
at their original location, but the newly created faces will still be there.

By default, the extrusion axis is the average of the face normals,
but this [Axis Locking](../../../../scene_layout/object/editing/transform/control/axis_locking.md) can be
changed by pressing an axis key (**X**, **Y**, or **Z**):

- Press once to use the corresponding global axis.
- Press twice to use the average of the faces' local axes.
- Press three times to disable axis locking (allows moving the faces anywhere).

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_extrude-region_face-before.png).
> Figure option: :width: 200px
Selected face.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_extrude-region_face-after.png).
> Figure option: :width: 200px
During extrude.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_tools_extrude-region_face-after-zaxis.png).
> Figure option: :width: 200px
Using the global Z axis.

After extruding, the following options are available in the [bpy.ops.screen.redo_last](../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel:

**Flip Normals**
Flip the normals of the newly created faces, as they might be pointing the wrong way
depending on the extrusion direction. See the [bpy.types.View3DOverlay.show_face_orientation](../../../../editors/3dview/display/overlays.md#^rst-8a88d7f0abbd520f)
overlay of the 3D Viewport to check whether they are correct.

**Dissolve Orthogonal Edges**
When enabled, newly created faces will be merged with surrounding existing faces
(potentially turning them into [n-gons](../../../../glossary/index.md#^rst-c760deee63cd5803)) *if* they form a flat surface together.

**[Orientation](../../../../editors/3dview/controls/orientation.md)**
Determines the extrusion axis to use.

**Mirror Editing**
Enabling this option moves the corresponding faces on the other side of the mesh *without*
extruding them, making it not very useful here.

**[Proportional Editing](../../../../editors/3dview/controls/proportional_editing.md)**
Enabling this option moves the surrounding unselected faces together with the extruded ones,
making it not very useful here.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/extrude_faces.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/face/extrude_faces.html)
