---
title: "Sort Elements"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/sort_elements.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/sort_elements.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/sort_elements.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.sort_elements`. ^rst-cf2588d3ea31119b

Reference anchor: `mesh-edit-sort-elements`. ^rst-51f089b1048e8bef

# Sort Elements

Section anchor. ^rst-a57451272ffd8530

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Sort Elements...**
Changes the internal storage order of the selected mesh elements.

**Hint**
To see the storage indices of the selected elements, first ensure the
[bpy.types.PreferencesView.show_developer_ui](../../../../editors/preferences/interface.md#^rst-2b58ff2e7ebff4e9) option is enabled in the Preferences,
then enable the [bpy.types.View3DOverlay.show_extra_indices](../../../../editors/3dview/display/overlays.md#^rst-3f8e333c04e2377d) overlay in the 3D Viewport.

**View Z Axis**
Sort along the active view's Z axis, from farthest to nearest.
**View X Axis**
Sort along the active view's X axis, from left to right.
**Cursor Distance**
Sort by distance from the [3D Cursor](../../../../editors/3dview/3d_cursor.md), from nearest to farthest.
**Material**
Sort faces by their [material slot](../../../../render/materials/assignment.md#^rst-4e7d3faf2c55032c) index, from lowest
to highest. The order of faces within each "material group" remains unchanged.
**Selected**
Move all selected elements to the beginning (without affecting their relative order).
Warning: This will also affect the indices of **unselected** elements!
**Randomize**
Randomize the order of the selected elements.
**Reverse**
Reverse the order of the selected elements.

The [bpy.ops.screen.redo_last](../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel has the following options:

**Type**
The sort order as described above.
**Elements**
Whether to sort vertices, edges, or faces. This is initially determined by the
current [selection mode](../../selecting/introduction.md#^rst-588c32dd7afc976b).
**Reverse**
Sort in the opposite order than the default one.
**Seed**
When using *Randomize*, changing the seed will result in a different order.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/sort_elements.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/sort_elements.html)
