---
title: "Bend"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/transform/bend.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/bend.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/bend.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.transform.bend`. ^rst-9ba84fe38e0532c0

# Bend

Section anchor. ^rst-385002ee575b966e

**UI reference**
:Mode:      Object and Edit Modes
:Menu:      **Object/Mesh/Curve/Surface → Transform → Bend**
:Shortcut:  **Shift-W**
This transformation bends part of the selection into a circle segment. It's similar to
[Warp](warp.md), except that here, the 3D Cursor
is on the circle instead of at the center.

**Table — structured rows**
Table option: :widths: 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_bend_example-clamp-1.png).
Before.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_bend_example-clamp-2.png).
Clamp on.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_bend_example-clamp-3.png).
Clamp off.

## Usage

Section anchor. ^rst-d8f99dbc302c302f

1. Align the 3D Viewport's [viewpoint](../../../../../editors/3dview/navigate/viewpoint.md) to the plane
    in which the bend should happen.
1. Place the [3D Cursor](../../../../../editors/3dview/3d_cursor.md) at the base of the bend. The geometry around
    this point will stay in place.
1. Place the mouse cursor so that the line between it and the 3D Cursor lies along the
    geometry to bend.
1. Press **Shift-W** to activate the tool and move the mouse to bend the geometry.

    - The distance between the mouse cursor and the 3D Cursor determines the bend radius
    and how much of the selected geometry is bent (instead of just rotated).
    Hold **Alt** to disable clamping and bend all selected geometry instead.
    - The angle between the original line and the new line determines the bend angle.

1. Press **LMB** or **Return** to confirm, or **RMB** or **Esc** to cancel.

**Note**
Unlike most other transform tools, *Bend* does not take into account the
[transform orientation](../../../../../editors/3dview/controls/orientation.md) or the
[pivot point](../../../../../editors/3dview/controls/pivot_point/index.md), instead always
using the view plane and the 3D Cursor.

**Hint**
Moving the mouse cursor around the 3D Cursor multiple times will correspondingly
bend the geometry over multiple circle revolutions.

## Options

Section anchor. ^rst-27b7d8f54db8c536

Unlike other operators, the Bend operator doesn't support the
[bpy.ops.screen.redo_last](../../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel.

## Example

Section anchor. ^rst-a794e23acdefe66e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_transform_bend_example-usage.png).
Multiple consecutive bends.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/bend.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/transform/bend.html)
