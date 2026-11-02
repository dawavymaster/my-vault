---
title: "Merge"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/merge.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/merge.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/merge.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.merge`. ^rst-f0ceda1efcd8b488

Reference anchor: `bpy.ops.mesh.remove_doubles`. ^rst-3e97c2a5265ec739

Reference anchor: `vertex-merging`. ^rst-4a2176f9745f16e4

# Merge

Section anchor. ^rst-3446a364d0d3197a

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Merge**,
**Context Menu → Merge**
- :Shortcut:  **M**

Merges the selected vertices together. The menu has the following options:

**At Center**
Merge all selected vertices into one vertex placed at their geometric center
(i.e. the average of their positions, not their bounding box center).
**At Cursor**
Merge all selected vertices into one vertex placed at the [3D Cursor](../../../../editors/3dview/3d_cursor.md).
**Collapse**
Merge each island of connected vertices into one vertex placed at the average position.
**At First**
Merge all selected vertices into the one that was selected first.
Only available in the *Vertex* selection mode.
**At Last**
Merge all selected vertices into the one that was selected last.
Only available in the *Vertex* selection mode.
**By Distance**
Merge each cluster of vertices that are closer to each other than a certain distance.

**Note**
*At First* and *At Last* depend on the selection order which is easily lost (e.g. by
changing the selection mode). They should typically be run right after making the selection.

**See also**
The [Weld Modifier](../../../modifiers/generate/weld.md) merges vertices by distance non-destructively.

## Options

Section anchor. ^rst-31b33648a3e16e0f

After merging, the following options are available in the [bpy.ops.screen.redo_last](../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel:

**Type**
The type of merge to perform.
**UVs**
Corrects the [UV coordinates](../../../../editors/uv/introduction.md) to avoid texture distortion.

*Merge By Distance* instead has the following options:

**Merge Distance**
Vertices closer than this distance will be merged.
**Centroid Merge**
Place each new vertex at the average position of the vertices that were merged together.
When disabled, the position of the original vertex closest to this average is used.
**Unselected**
Allow merging selected vertices with unselected ones.
**Sharp Edges**
If the mesh uses [smooth shading](../../../../scene_layout/object/editing/shading.md#^rst-00db34d9826fe1c6) and has
[custom split normals](../../structure.md#^rst-16b24155fe7ed35b), this option will add
[edge marks](../edge/edge_data.md#^rst-c489de310315e868) where needed so that sharp edges will
remain sharp after merging.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/merge.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/merge.html)
