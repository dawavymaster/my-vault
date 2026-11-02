---
title: "Mirror"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/mirror.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/mirror.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/mirror.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Mirror

Section anchor. ^rst-d4163f60787a7230

## Interactive Mirror

Section anchor. ^rst-2e6314ba0843ee91

**UI reference**
:Mode:      Object and Edit Modes
:Menu:      **Object/Mesh/Curves → Mirror → Interactive Mirror**
:Shortcut:  **Ctrl-M**
The *Mirror* operator flips the selected elements around the
[Pivot Point](../../../../editors/3dview/controls/pivot_point/index.md) along an axis of the
[Transformation Orientation](../../../../editors/3dview/controls/orientation.md).
Mirroring is equivalent to scaling the selection by -1 along the selected axis,
but it offers a faster and more direct workflow.

**Hint**
After mirroring a mesh, the face normals tend to get flipped inside out
(see the [bpy.types.View3DOverlay.show_face_orientation](../../../../editors/3dview/display/overlays.md#^rst-8a88d7f0abbd520f) overlay).
The [Flip Normals](normals.md#^rst-70fbede50d984e81) operator can fix this.

**See also**
- The [Symmetrize](symmetrize.md) operator creates a mirrored
copy of the mesh.
- The [Mirror Modifier](../../../modifiers/generate/mirror.md) creates a mirrored copy that's
automatically kept up to date.

### Usage

Section anchor. ^rst-98e5667fb5b1b610

1. Place the pivot point at the desired mirror location.
1. When not mirroring along a global axis, ensure the transform orientation has an axis
    pointing along the desired mirror direction (perpendicular to the mirror plane).
1. Press **Ctrl-M** to activate the *Mirror* operator.
1. Choose an axis by dragging with **MMB** or by pressing **X**, **Y**, or **Z**.
    (The chosen axis is shown at the top of the 3D Viewport.) Press an axis key a second
    time to toggle between the transform orientation axis and the global axis.
1. Press **LMB** or **Return** to confirm, or **RMB** or **Esc** to cancel.

### Options

Section anchor. ^rst-d458d0bf6e123b8d

**Orientation**
The transform orientation to take the *Constraint Axis* from.

**Constraint Axis**
The axis (or axes) to mirror across.
For example, mirroring across the X axis flips the selection horizontally.

## X/Y/Z Global

Section anchor. ^rst-a05d21defe0bafcd

**UI reference**
:Mode:      Object and Edit Modes
:Menu:      **Object/Mesh/Curves → Mirror → X/Y/Z Global**
These operations perform a non-interactive mirror along the global X, Y, or Z axis.

## X/Y/Z Local

Section anchor. ^rst-e972a4b194397b07

**UI reference**
:Mode:      Object and Edit Modes
:Menu:      **Object/Mesh/Curves → Mirror → X/Y/Z Local**
These operations perform a non-interactive mirror along the object's local X, Y, or Z axis.

## Examples

Section anchor. ^rst-ffacbcb552e674b2

Mirroring along the global X axis around the object origin:

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_mirror_cursor-before.png).
> Figure option: :width: 320px
Mesh before mirroring.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_mirror_individual-after.png).
> Figure option: :width: 320px
Mesh after mirroring.

Mirroring around the [3D Cursor](../../../../editors/3dview/3d_cursor.md):

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_mirror_cursor-before.png).
> Figure option: :width: 320px
Mesh before mirroring.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_mirror_cursor-after.png).
> Figure option: :width: 320px
Mesh after mirroring.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/mirror.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/mirror.html)
