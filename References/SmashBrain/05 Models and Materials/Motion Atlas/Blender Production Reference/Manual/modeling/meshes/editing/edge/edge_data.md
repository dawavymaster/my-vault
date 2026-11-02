---
title: "Edge Data"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/edge/edge_data.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/edge_data.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/edge_data.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Edge Data

Section anchor. ^rst-6a5179044c1f3e68

The operators below change edge properties which in turn influence certain tools or modifiers.
To quickly access an operator that doesn't have its own shortcut, press **Ctrl-E**
to open the **Edge** menu as a popover at the mouse cursor.

Reference anchor: `bpy.ops.transform.edge_bevelweight`. ^rst-5a879dd9d4dd3e2f

## Edge Bevel Weight

Section anchor. ^rst-f44b49bb63616499

**UI reference**
:Mode:      Edit Mode
:Menu:      **Edge → Edge Bevel Weight**
Interactively changes the [Bevel Weight](../mesh/transform/basic.md#^rst-702ab421b2691316) of the selected edges.
After clicking the menu item, move the mouse to change the weight or type a (positive or negative)
number to add to the existing weight. (The value is shown at the top of the 3D Viewport.)
Then press **LMB** or **Return** to confirm, or **RMB** or **Esc** to cancel.

The Bevel Weight can also be seen and changed in the
[Sidebar](../mesh/transform/basic.md#^rst-8bcd431f17e26cc2).

Reference anchor: `bpy.ops.transform.edge_crease`. ^rst-49314f9504b29740

## Edge Crease

Section anchor. ^rst-46199e8acc7a9011

**UI reference**
:Mode:      Edit Mode
:Menu:      **Edge → Edge Crease**
:Shortcut:  **Shift-E**
Interactively changes the [Crease](../mesh/transform/basic.md#^rst-702ab421b2691316) amount of the selected edges.
After clicking the menu item or pressing the shortcut, move the mouse to change the value
or type a (positive or negative) number to add to the existing value. (The value is shown
at the top of the 3D Viewport.) Then press **LMB** or **Return** to confirm,
or **RMB** or **Esc** to cancel.

The Crease value can also be seen and changed in the
[Sidebar](../mesh/transform/basic.md#^rst-8bcd431f17e26cc2).

Reference anchor: `bpy.ops.mesh.mark_seam`. ^rst-9601328a46d99d18

## Mark/Clear Seam

Section anchor. ^rst-a9d4b14b95273ab4

**UI reference**
:Mode:      Edit Mode
:Menu:      **Edge → Mark/Clear Seam**
Mark or unmark the selected edges as being
[UV Seams](../../uv/unwrapping/seams.md).

Reference anchor: `bpy.ops.mesh.mark_sharp`. ^rst-c489de310315e868

## Mark/Clear Sharp

Section anchor. ^rst-6e90e6a4518182a8

**UI reference**
:Mode:      Edit Mode
:Menu:      **Edge → Mark/Clear Sharp**
Mark or unmark the selected edges as being Sharp. This property is used for the following:

- Making edges appear sharp, and faces appear flat, in meshes that are otherwise
[smoothly shaded](../../../../scene_layout/object/editing/shading.md#^rst-00db34d9826fe1c6). Specifically, this is done by changing
the [normals](../../structure.md#^rst-fb1b94549a36d557) of vertices that are connected to
at least two Sharp edges.
- Indicating which edges should be affected by the [Edge Split Modifier](../../../modifiers/generate/edge_split.md).
- Indicating which edges should *not* be affected by the [Smooth By Angle Modifier](../../../modifiers/normals/smooth_by_angle.md)
and the [Weighted Normal Modifier](../../../modifiers/normals/weighted_normal.md).
- Exporting smoothing groups to external file formats (e.g. [FBX](../../../../files/import_export/fbx_legacy.md),
[OBJ](../../../../files/import_export/obj.md)).

Internally, the Sharp state is stored in the `sharp_edge` [attribute](../../../geometry_nodes/attributes_reference.md#^rst-3a6ae89b37bafd76).

**See also**
- [Is Edge Smooth Node](../../../geometry_nodes/mesh/read/is_edge_smooth.md)
- [Set Shade Smooth Node](../../../geometry_nodes/mesh/write/set_shade_smooth.md)

Reference anchor: `bpy.ops.mesh.set_sharpness_by_angle`. ^rst-97779faf598bca63

## Set Sharpness by Angle

Section anchor. ^rst-1fcc35a0031c0b2a

**UI reference**
:Mode:      Edit Mode
:Menu:      **Edge → Set Sharpness by Angle**
Sets the [sharp edge attribute](../../../geometry_nodes/attributes_reference.md#^rst-3a6ae89b37bafd76)
based on the angle between neighboring faces.

**Angle**
Maximum angle between face normals that will be considered as smooth.
**Extend**
Add new sharp edges without clearing existing sharp edges.

Reference anchor: `bpy.ops.mesh.mark_freestyle_edge`. ^rst-5c28ca431289ef7d

## Mark/Clear Freestyle Edge

Section anchor. ^rst-f7f3b2c57e3b8180

**UI reference**
:Mode:      Edit Mode
:Menu:      **Edge → Mark/Clear Freestyle Edge**
Marks or unmarks the selected edges as requiring Freestyle lines.
See [freestyle-edge-marks](../../../../render/freestyle/view_layer/line_set.md#^rst-5c5278d78e390db4).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/edge_data.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/edge/edge_data.html)
