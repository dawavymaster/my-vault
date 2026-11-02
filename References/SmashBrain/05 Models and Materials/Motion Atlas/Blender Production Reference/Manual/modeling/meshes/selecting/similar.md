---
title: "Select Similar"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/selecting/similar.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/similar.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/similar.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.select_similar`. ^rst-1eff7064dd47a716

# Select Similar

Section anchor. ^rst-c0dc33811ac81dab

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Similar**
:Shortcut:  **Shift-G**
Selects all mesh elements that are similar in a certain way to one that's already selected.
The list of comparable properties depends on the current selection mode:

**Vertex Selection Mode:**
**Normal**
Compare the direction of the normal vector.
**Amount of Adjacent Faces**
Compare the number of neighboring faces.
**Vertex Groups**
Check whether the vertex is a member of any of the same
[vertex groups](../properties/vertex_groups/introduction.md).
The weight values are ignored.
**Amount of Connecting Edges**
Compare the number of neighboring edges.
**Vertex Crease**
Compare the [Crease](../editing/mesh/transform/basic.md#^rst-68df5031e9379cff) value.

**Edge Selection Mode:**
**Length**
Compare the edge length.
**Direction**
Compare the direction vector of the edge.
**Amount of Faces Around an Edge**
Compare the number of neighboring faces.
**Face Angles**
Compare the angle between the two neighboring faces.
**Crease**
Compare the [Crease](../editing/mesh/transform/basic.md#^rst-13c9bfed8e7d1d3e) value.
**Bevel**
Compare the [Bevel Weight](../editing/mesh/transform/basic.md#^rst-702ab421b2691316).
**Seam**
Compare the [UV Seam](../uv/unwrapping/seams.md) mark.
**Sharpness**
Compare the [Sharp](../editing/edge/edge_data.md#^rst-c489de310315e868) mark.
**Freestyle Edge Marks**
Compare the [Freestyle](../../../render/freestyle/view_layer/line_set.md#^rst-5c5278d78e390db4) mark.

**Face Selection Mode:**
**Material**
Compare the face material.
**Area**
Compare the area.
**Polygon Sides**
Compare the number of edges.
**Perimeter**
Compare the sum of the edge lengths.
**Normal**
Compare the direction of the normal vector.
**Coplanar**
Similar to *Normal*, but only grows the existing selection at its borders instead of
adding faces from anywhere on the mesh. This is essentially the same as
[Select Linked Flat Faces](linked.md#^rst-7cc1e3a6ee7a5de6).
**Flat/Smooth**
Compare the face [shading mode](../editing/face/shading.md).
**Freestyle Face Marks**
Compare the [Freestyle](../../../render/freestyle/view_layer/line_set.md#^rst-75ffa02076af297f) mark.

After selecting a property from the menu, further options are available in the
[bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel:

**Compare**
How to compare numerical properties:

- :Equal: Select items with the same value.
- :Greater: Select items with a larger or equal value.
- :Less: Select items with a smaller or equal value.

**Threshold**
Tolerance for numerical properties that *almost* match the searched value.

Reference anchor: `bpy.ops.mesh.select_similar_region`. ^rst-4ac098316de67e58

## Face Regions

Section anchor. ^rst-cd12644d0b0055a9

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Similar → Face Regions**
For each region of connected faces in the selection, finds and selects other regions that have
the same topology.

**Table — structured rows**
Table option: :widths: 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_similar_face-regions_before.png).
Initial selection.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_selecting_similar_face-regions_after.png).
After running Select Similar Face Regions.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/similar.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/selecting/similar.html)
