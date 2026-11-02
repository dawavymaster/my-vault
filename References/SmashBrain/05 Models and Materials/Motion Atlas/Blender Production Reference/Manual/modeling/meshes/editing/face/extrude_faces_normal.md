---
title: "Extrude Faces Along Normals"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/face/extrude_faces_normal.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/extrude_faces_normal.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/extrude_faces_normal.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.view3d.edit_mesh_extrude_move_shrink_fatten`. ^rst-119bab8a6c76712f

# Extrude Faces Along Normals

Section anchor. ^rst-daf9490eaf4494bd

**UI reference**
:Mode:      Edit Mode
:Tool:      **Toolbar → Extrude Along Normals**
:Menu:      **Face → Extrude Faces Along Normals**,
**Mesh → Extrude → Extrude Faces Along Normals**

This tool is similar to [Extrude Faces](extrude_faces.md), but instead of moving
all vertices along the same axis, it moves each vertex along its normal. This means an outward
extrusion on a convex surface will make the faces larger, for example.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_extrude-faces-normal_before.png).
Before extrusion

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_extrude-faces-normal_extrude-standard.png).
Regular extrusion

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_extrude-faces-normal_extrude-normals.png).
Extrusion along normals

After extruding, the following options are available in the [bpy.ops.screen.redo_last](../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel:

**Flip Normals**
Flip the normals of the newly created faces, as they might be pointing the wrong way
depending on the extrusion direction. See the [bpy.types.View3DOverlay.show_face_orientation](../../../../editors/3dview/display/overlays.md#^rst-8a88d7f0abbd520f)
overlay of the 3D Viewport to check whether they are correct.

**Dissolve Orthogonal Edges**
When enabled, newly created faces will be merged with surrounding existing faces
(potentially turning them into [n-gons](../../../../glossary/index.md#^rst-c760deee63cd5803)) *if* they form a flat surface together.

**Offset**
Distance to move the vertices.

**Offset Even**
When disabled, each vertex is offset by the same distance. When enabled, each *face* is offset
by the same distance.

This option can also be toggled while extruding by pressing **S** or holding **Alt**.
(These shortcuts are shown in the status bar.)

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_extrude-faces-normal_offset-even-before.png).
Before extrusion

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_extrude-faces-normal_offset-even-off.png).
Offset Even off (default)

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_extrude-faces-normal_offset-even-on.png).
Offset Even on

**Mirror Editing**
Enabling this option moves the corresponding vertices on the other side of the mesh *without*
extruding any faces, making it not very useful here.

**[Proportional Editing](../../../../editors/3dview/controls/proportional_editing.md)**
Enabling this option also moves the surrounding unselected vertices along their normals,
making it not very useful for extrusion.

**See also**
[Shrink/Fatten](../mesh/transform/shrink-fatten.md) for moving vertices along their
normal without extruding.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/extrude_faces_normal.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/face/extrude_faces_normal.html)
