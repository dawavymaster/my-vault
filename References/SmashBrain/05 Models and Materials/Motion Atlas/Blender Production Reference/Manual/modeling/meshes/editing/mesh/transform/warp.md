---
title: "Warp"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/transform/warp.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/warp.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/warp.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

# Warp

Section anchor. ^rst-513a84d4c10e6835

**UI reference**
:Mode:      Edit Modes
:Menu:      **Object/Mesh/Curve/Surface → Transform → Warp**
This transformation bends part of the selection into a circle segment.
It's similar to [Bend](bend.md),
except that here, the 3D Cursor is at the center instead of on the circle.

## Usage

Section anchor. ^rst-a0bb35a6ea71fdd7

1. Align the 3D Viewport's [viewpoint](../../../../../editors/3dview/navigate/viewpoint.md) to the plane
    in which the warp should happen.
1. Place the [3D Cursor](../../../../../editors/3dview/3d_cursor.md) at the center point for the warp.
1. Click *Warp* in the menu.
1. Adjust the options in the [bpy.ops.screen.redo_last](../../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_warp_mesh.png).
Before.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_warp_mesh-90.png).
Warp Angle 90°.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_warp_mesh-180.png).
Warp Angle 180°.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_warp_mesh-360.png).
Warp Angle 360°.

**Note**
Unlike most other transform tools, *Warp* does not take into account the
[transform orientation](../../../../../editors/3dview/controls/orientation.md) or the
[pivot point](../../../../../editors/3dview/controls/pivot_point/index.md), instead always
using the view plane and the 3D Cursor.

## Options

Section anchor. ^rst-1bcd14b8edb53307

**Warp Angle**
The size of the circle segment along which to bend the selection.
**Offset Angle**
Direction angle for the line going from the 3D Cursor to the center of the selection.
A value of 0° means straight up, and higher values go clockwise.
**Min/Max**
Distance from the above centerline to the leftmost/rightmost part of geometry that will
be included in the circle segment. The geometry that "sticks out of" these limits
will be rotated but not bent.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_warp_properties.png).
Warping with an Offset Angle of 45°, a Min and Max of -0.5 and 0.5,
and a Warp Angle of 90°.

## Example

Section anchor. ^rst-a794e23acdefe66e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_warp_text.jpg).
Text wrapped around logo.

This was made by creating the Blender logo and text as separate objects.
The text was [converted](../../../../../scene_layout/object/editing/convert.md)
to a mesh and then warped around the logo.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/warp.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/transform/warp.html)
