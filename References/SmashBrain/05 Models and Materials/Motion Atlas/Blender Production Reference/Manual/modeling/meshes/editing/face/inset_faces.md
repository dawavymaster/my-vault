---
title: "Inset Faces"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/face/inset_faces.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/inset_faces.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/inset_faces.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.inset`. ^rst-0e41c7e50e8db9d0

Reference anchor: `tool-mesh-inset_faces`. ^rst-7acb252f78a15f53

# Inset Faces

Section anchor. ^rst-6b3a592ff4527475

**UI reference**
:Mode:      Edit Mode
:Tool:      **Toolbar → Inset Faces**
:Menu:      **Face → Inset Faces**
:Shortcut:  **I**
This tool creates a border of faces around the selected faces, then allows adjusting
the thickness of that border by moving the mouse. As the border becomes thicker, the
outermost selected faces become thinner (while the inner ones stay the same).

While insetting, it's also possible to adjust the depth of the inset by holding
**Ctrl**. Just like [Extrude Faces Along Normals](extrude_faces_normal.md),
this moves each selected vertex along its normal and can result in *all* faces changing their size.

Once the inset looks good, press **LMB** or **Return** to confirm.
Alternatively, press **RMB** or **Esc** to cancel.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_inset-faces_before.png).
Faces selected.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_inset-faces_after.png).
First inset using only Thickness.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_inset-faces_after-2.png).
Second inset using only Depth.

It's also possible to inset multiple disjoint "patches" of faces in one go.

## Options

Section anchor. ^rst-60faecc8da7ef53c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_inset-faces_options.png).
> Figure option: :align: right
Inset operator options.

The keyboard shortcuts listed below can be used while insetting and are also shown in the status bar.

**Boundary **B****
Also create border faces at boundary edges (that is, edges that are only part of one face instead of two).

**Offset Even**
Maintain an even border width along the edges. When disabled, the border width will be
even at the corners instead.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_inset-faces_offset-even-on.png).
Offset Even enabled (default).

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_inset-faces_offset-even-off.png).
Offset Even disabled.

**Offset Relative**
Scale the Thickness and Depth offset of each border vertex by the average length of its two
neighboring border edges.

**Edge Rail**
Align the new edges between the border faces to the existing edges between the inset faces.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_inset-faces_edge-rail-off.png).
Edge Rail disabled.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_inset-faces_edge-rail-on.png).
Edge Rail enabled.

**Thickness**
The thickness of the newly created border faces.
**Depth **Ctrl****
The distance to raise or lower the inset faces.
**Outset **O****
Make the newly created border grow outward instead of inward.
**Select Outer**
Switch the selection to the newly created border faces.
**Individual **I****
Inset each face individually (instead of insetting each patch of faces as a connected whole).
**Interpolate**
Interpolate mesh data for the newly created border vertices: UVs, Color Attributes,
vertex group weights, etc.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/inset_faces.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/face/inset_faces.html)
