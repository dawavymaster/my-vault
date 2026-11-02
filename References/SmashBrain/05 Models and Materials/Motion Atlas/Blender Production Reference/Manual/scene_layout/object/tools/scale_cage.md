---
title: "Scale Cage"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/tools/scale_cage.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/tools/scale_cage.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/tools/scale_cage.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `tool-scale-cage`. ^rst-48454d5fc2b587aa

# Scale Cage

Section anchor. ^rst-6f04856acb883f6f

**UI reference**
:Mode:      Object and Edit Modes
:Tool:      **Toolbar → Scale → Scale Cage**
The *Scale Cage* tool is a bounding box around the object(s) which scales objects from a particular point or axis.
The tool works by selecting a scale point and dragging inwards or outwards to adjust the scale accordingly.
The origin for the scale will be from the point on the cube directly opposite from the point selected.
Selecting points on the faces of the cube scales along one axis,
selecting points on the edges of the cube scales along two axes,
and selecting points on the vertices of the cube scales along all three axes.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_tools_scale-cage_example.png).
> Figure option: :align: center
Scale Cage tool.

## Tool Settings

Section anchor. ^rst-7ae37a5a7d9812b4

**Orientation**
Aligns the transformation axes to a specified orientation constraint.
See [Transform Orientations](../../../editors/3dview/controls/orientation.md) for more information.

## Options

Section anchor. ^rst-811271f58222e9f6

**Scale X, Y, Z**
The amount to resize the selection on their respective axis.

**Orientation**
Aligns the transformation axes to a specified orientation constraint.
See [Transform Orientations](../../../editors/3dview/controls/orientation.md) for more information.

**Proportional Editing**
The extruded face will affect nearby geometry.
See [Proportional Editing](../../../editors/3dview/controls/proportional_editing.md) for a full reference.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/tools/scale_cage.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/tools/scale_cage.html)
