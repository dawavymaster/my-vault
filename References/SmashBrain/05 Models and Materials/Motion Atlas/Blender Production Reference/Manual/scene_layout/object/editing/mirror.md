---
title: "Mirror"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/mirror.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/mirror.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/mirror.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.transform.mirror`. ^rst-4c79cf2f928b2ea9

# Mirror

Section anchor. ^rst-fa7659b8485fec49

## Interactive Mirror

Section anchor. ^rst-4e81ba5069724e06

**UI reference**
:Mode:      Object and Edit Modes, Video Sequencer Preview
:Menu:      **Object/Mesh/Curves/Strip → Mirror → Interactive Mirror**
:Shortcut:  **Ctrl-M**
The *Mirror* operator flips the selected elements across a chosen axis.
Mirroring objects, geometry, or curves is equivalent to scaling the selection by -1 along the selected axis,
but it offers a faster and more direct workflow.

When mirroring VSE strips, the selected axis' [mirror value](../../../video_editing/edit/montage/strips/strip_properties.md#^rst-65477a3e5c87f3cf) gets changed instead
of scaling by -1. The rotation and position are also changed to achieve the same effect as when mirroring objects.

The mirror is relative to the [Transformation Orientation](../../../editors/3dview/controls/orientation.md)
and [Pivot Point](../../../editors/3dview/controls/pivot_point/index.md)
This gives full control over how and where the mirroring occurs, for example:

- Position the pivot point wherever you want the center of symmetry.
- Choose a transformation orientation (e.g. *Global*, *Local*, *Normal*).
- Select an axis (X, Y, or Z) along which to mirror.

**Tip**
To mirror non-destructively, use the [Mirror Modifier](../../../modeling/modifiers/generate/mirror.md).

### Usage

Section anchor. ^rst-cadf179f8a3e54c0

To mirror along a specific axis:

- Press **Ctrl-M**, then **X**, **Y**, or **Z** to select an axis.
- Pressing the same key again toggles the orientation between the active
[Transform Orientation](../../../editors/3dview/controls/orientation.md) and the global orientation.
- Hold **MMB** and drag to mirror interactively in the desired direction.

### Properties

Section anchor. ^rst-bb8bddb70783a01d

**Orientation**
The [Transform Orientation](../../../editors/3dview/controls/orientation.md) used to align the X, Y, and Z axes.

**Constraint Axis**
The axis (or axes) to mirror across.
For example, mirroring across the X axis flips the selection horizontally.

## X/Y/Z Global

Section anchor. ^rst-a05d21defe0bafcd

**UI reference**
:Mode:      Object and Edit Modes, Video Sequencer Preview
:Menu:      **Object/Mesh/Curves/Strip → Mirror → X/Y/Z Global**
These operations perform a non-interactive mirror along the global X, Y, or Z axis.

**X Global**
Mirrors the selection along the global X axis.
**Y Global**
Mirrors the selection along the global Y axis.
**Z Global**
Mirrors the selection along the global Z axis.

## X/Y/Z Local

Section anchor. ^rst-8956ab6ec2162469

**UI reference**
:Mode:      Object and Edit Modes, Video Sequencer Preview
:Menu:      **Object/Mesh/Curves/Strip → Mirror → X/Y/Z Local**
These operations perform a non-interactive mirror along the object's local axes.

**X Local**
Mirrors the selection along the object's local X axis.
**Y Local**
Mirrors the selection along the object's local Y axis.
**Z Local**
Mirrors the selection along the object's local Z axis.

## Examples

Section anchor. ^rst-8908c194fc2b05b5

**Table: Mirror around the individual origins. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_mirror_cursor-before.png).
> Figure option: :width: 320px
Mesh before mirroring.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_mirror_individual-after.png).
> Figure option: :width: 320px
Mesh after mirroring along the X axis.

The next example shows mirroring around the *3D Cursor*, with the orientation set to *Local*:

**Table: Mirror around the 3D Cursor. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_mirror_cursor-before.png).
> Figure option: :width: 320px
Mesh before mirroring.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_mirror_cursor-after.png).
> Figure option: :width: 320px
Mesh after mirroring along the X axis using the 3D Cursor as the pivot point.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/mirror.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/mirror.html)
