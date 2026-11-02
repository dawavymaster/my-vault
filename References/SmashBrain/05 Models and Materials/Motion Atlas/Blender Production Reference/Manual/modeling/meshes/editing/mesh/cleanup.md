---
title: "Clean Up"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/cleanup.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/cleanup.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/cleanup.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Clean Up

Section anchor. ^rst-becc054f951c7bdc

These operators can automatically clean up certain types of messy geometry.

Reference anchor: `bpy.ops.mesh.delete_loose`. ^rst-fc9114aef4ecb5f7

## Delete Loose

Section anchor. ^rst-ca2c4c229488aa92

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Clean up → Delete Loose**
Deletes the selected vertices, edges, and optionally faces that aren't connected
to anything.

Reference anchor: `bpy.ops.mesh.decimate`. ^rst-b1b340ea6492f921

## Decimate Geometry

Section anchor. ^rst-bf79139834a413e5

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Clean up → Decimate Geometry**
Reduces the face count of the selected geometry while minimizing shape changes.

**Ratio**
The target triangle count ratio. For example, enter 0.4 to keep collapsing edges
until the triangle count is 40% of the original.
**Vertex Group**
Use the active vertex group when choosing which edges to collapse.
The higher the vertex weights for an edge, the more likely it is to be chosen,
even taking priority over "better" (shorter) candidates.

**Weight**
Factor by which to multiply the vertex weights.
**Invert**
Inverts the vertex weights, making edges with *lower* weights get collapsed first.
**Symmetry**
Maintain symmetry on either the *X*, *Y*, or *Z* axis.

**See also**
The [Decimate Modifier](../../../modifiers/generate/decimate.md) in *Collapse* mode
performs the same operation non-destructively.

Reference anchor: `bpy.ops.mesh.dissolve_degenerate`. ^rst-4a5f941e29d52386

## Degenerate Dissolve

Section anchor. ^rst-0a715ed3c47e54b3

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Clean up → Degenerate Dissolve**
Collapses any selected edges that are shorter than a certain length.
This also results in the removal of small faces.

If two vertices are near to each other but are not connected by an edge,
they will not be merged; see [Merge By Distance](merge.md#^rst-3e97c2a5265ec739)
for an alternative.

**Merge Distance**
Edges shorter than this length will be collapsed.

## Limited Dissolve

Section anchor. ^rst-42a20bf6f18a7238

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Clean up → Limited Dissolve**
See [bpy.ops.mesh.dissolve_limited](delete.md#^rst-b77c9668ba30452d).

Reference anchor: `bpy.ops.mesh.face_make_planar`. ^rst-fb2ad7c473627099

## Make Planar Faces

Section anchor. ^rst-2dbab391d471d115

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Clean up → Make Planar Faces**
Flattens the selected faces.

**Factor**
The flattening strength for each iteration. Note that even a value of 1 may not be enough to
get faces perfectly flat -- increase the *Iterations* in that case.
**Iterations**
Number of times to repeat the operation.

Reference anchor: `bpy.ops.mesh.vert_connect_nonplanar`. ^rst-2af2d232861c9d22

## Split Non-Planar Faces

Section anchor. ^rst-0ba191a503693985

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Clean up → Split Non-Planar Faces**
Splits any selected faces that are bent beyond a given limit.

**Max Angle**
Faces that are bent by more than this angle will be split.

**Hint**
You can use [bpy.ops.mesh.edge_rotate](../edge/rotate_edge.md#^rst-4c86d09e9dcbe05c) if you'd rather have certain
newly created edges point in a different direction.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_cleanup_split-non-planar-before.png).
Original mesh.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_cleanup_split-non-planar-after.png).
Result of Split Non-Planar Faces.

Reference anchor: `bpy.ops.mesh.vert_connect_concave`. ^rst-7bc86fb0a3aa6dc2

## Split Concave Faces

Section anchor. ^rst-8117a4b1e6e50379

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Clean up → Split Concave Faces**
Splits any selected [concave](../../../../glossary/index.md#^rst-b2dd9a527a893901) faces so that only convex ones remain.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_cleanup_split-concave-before.png).
Original mesh.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_cleanup_split-concave-after.png).
Result of Split Concave Faces.

## Merge by Distance

Section anchor. ^rst-c972331b8bcdf368

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Clean up → Merge by Distance**
Merges the selected vertices that are closer to each other than a certain distance.

**Merge Distance**
Vertices closer than this distance will be merged.
**Unselected**
Allow merging selected vertices with unselected ones.
**Sharp Edges**
If the mesh uses [smooth shading](../../../../scene_layout/object/editing/shading.md#^rst-00db34d9826fe1c6) and has
[custom split normals](../../structure.md#^rst-16b24155fe7ed35b), this option will add
[edge marks](../edge/edge_data.md#^rst-c489de310315e868) where needed so that sharp edges will
remain sharp after merging.

**See also**
The [bpy.types.WeldModifier](../../../modifiers/generate/weld.md#^rst-e4ef59aae5f5019d) performs this operation non-destructively.

Reference anchor: `bpy.ops.mesh.fill_holes`. ^rst-b0da75528ead13cd

## Fill Holes

Section anchor. ^rst-f27018f51bd2ea50

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Clean up → Fill Holes**
Fills each hole in the selected geometry with a face.

**Sides**
The maximum number of sides: if a hole has more edges than this number,
it will not be filled. Set to 0 to fill all holes.

**See also**
For filling a large hole that has many edges,
[Face Fill](../face/fill.md) or
[Grid Fill](../face/grid_fill.md) may be a better option.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/cleanup.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/cleanup.html)
