---
title: "Subdivide"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/edge/subdivide.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/subdivide.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/subdivide.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.subdivide`. ^rst-50d09b97eab16b74

# Subdivide

Section anchor. ^rst-cf597f4bd2457922

**UI reference**
:Mode:      Edit Mode
:Menu:      **Edge → Subdivide**
Subdividing adds resolution to the mesh by dividing faces or edges into smaller units.

This process follows a few rules depending on the situation:

- When only one edge of a triangle or [Quad](../../../../glossary/index.md#^rst-37c7933af22f0949) is selected,
that face is turned into a quad or [N-gon](../../../../glossary/index.md#^rst-c760deee63cd5803) respectively.
If the *Create N-Gons* option is disabled, the face is split into triangles instead.
- When two edges of a face are selected:

- If the face is a triangle, a new edge is created between the two new vertices,
subdividing the triangle into a triangle and a quad.
- If the face is a quad and the edges are neighbors, the face is split according
to the *Quad Corner Type* setting (see below).
- If the face is a quad and the edges are opposite,
the quad is just subdivided in two quads by the edge linking the two new vertices.

- When three edges of a face are selected:

- If the face is a triangle, this means the whole face is selected and
it is subdivided into four smaller triangles.
- If the face is a quad, first the two opposite edges are subdivided as described above.
Then, the "middle" edge is subdivided, affecting its new "sub-quad" as described above for only one edge.

- When all four edges of a quad are selected, the face is subdivided into four smaller quads.
- When one or more edges of an N-gon are selected,
the individual edges will be subdivided but the face will stay unsubdivided.

## Options

Section anchor. ^rst-747656c84dfb1c6d

These options are available in the [Adjust Last Operation](../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel after
running the operator:

**Number of Cuts**
The number of cuts per edge to make. By default this is 1, cutting edges in half.
A value of 2 will cut them into thirds, and so on.
**Smoothness**
Displaces subdivisions to maintain approximate curvature.
The effect is similar to the way the [Subdivision Surface Modifier](../../../modifiers/generate/subdivision_surface.md)
might deform the mesh.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_smooth-before.png).
> Figure option: :width: 200px
Mesh before subdividing.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_smooth-none.png).
> Figure option: :width: 200px
Subdivided with no smoothing.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_smooth-after.png).
> Figure option: :width: 200px
Subdivided with Smoothness set to 1.

**Create N-Gons**
When unchecked, forces the subdivision to create triangles or quads instead of n-gons
(see examples below).
**Quad Corner Type**
Controls the subdivision for quads with two selected, neighboring edges.

**Inner Vertices**
The selected edges are subdivided, then an edge is created between the two new vertices,
creating a small triangle. This edge is also subdivided,
and the "inner vertex" thus created is linked by another edge to the one opposite
to the original selected edges. This results in a triangle and two quads.
**Path**
The selected edges are subdivided, then new edges are created between the new vertices
as well as the existing outer vertices. This results in two triangles and a quad.
**Straight Cut**
The selected edges are subdivided, then an edge is created between
the two new vertices, creating a small triangle and N-gon.
If *Create N-Gons* is unchecked, this option works like *Inner Vertices* instead.
**Fan**
The quad is subdivided into a fan of a quad and two triangles,
the common vertex being the one opposite to the selected edges.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_two-edges-quad-innervert.png).
> Figure option: :width: 200px
Inner Vertices corner type.
**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_two-edges-quad-path.png).
> Figure option: :width: 200px
Path corner type.
**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_two-edges-quad-straight_cut.png).
> Figure option: :width: 200px
Straight Cut corner type.
**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_two-edges-quad-fan2.png).
> Figure option: :width: 200px
Fan corner type.
**Fractal**
Displaces the vertices in random directions after the mesh is subdivided.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_fractal-before.png).
> Figure option: :width: 200px
Plane before subdivision.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_fractal-none.png).
> Figure option: :width: 200px
Regular subdivision.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_fractal-after1.png).
> Figure option: :width: 200px
Same mesh with fractal added.

**Along Normal**
Causes the vertices to move along their normals, instead of random directions.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_fractal-along-normal.png).
> Figure option: :width: 200px
Along Normal set to 1.

**Random Seed**
Changes the random seed of the *Fractal* noise function, producing a different result for each seed value.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_fractal-after2.png).
> Figure option: :width: 200px
Same mesh with a different seed value.

**See also**
[Randomize](../mesh/transform/randomize.md) randomly displaces vertices without
subdividing first.

## Examples

Section anchor. ^rst-68790f2ca8f0787c

Below are some examples illustrating edge subdivision in various scenarios.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_before.png).
> Figure option: :width: 300px
The sample mesh.

### One Edge

Section anchor. ^rst-b75bd5ebc19d382d

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_one-edge.png).
> Figure option: :width: 250px
One edge.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_one-edge-tri.png).
> Figure option: :width: 250px
*Create N-Gons* unchecked.

### Two Tri Edges

Section anchor. ^rst-7216ab2ca914a73c

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_two-edges-tri.png).
> Figure option: :width: 250px
Two tri edges.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_two-edges-tri-tri.png).
> Figure option: :width: 250px
*Create N-Gons* unchecked.

### Two Opposite Quad Edges

Section anchor. ^rst-e5a0bf347f1b93a1

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_two-edges-opposite.png).
> Figure option: :width: 250px
Two quad edges.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_two-edges-opposite-tri.png).
> Figure option: :width: 250px
*Create N-Gons* unchecked.

### Two Adjacent Quad Edges

Section anchor. ^rst-dbae49af7f42f6e4

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_two-edges-quad-innervert.png).
> Figure option: :width: 250px
Inner Vertices corner type.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_two-edges-quad-innervert-tri.png).
> Figure option: :width: 250px
*Create N-Gons* unchecked.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_two-edges-quad-path.png).
> Figure option: :width: 250px
Path corner type.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_two-edges-quad-path-tri.png).
> Figure option: :width: 250px
*Create N-Gons* unchecked.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_two-edges-quad-straight_cut.png).
> Figure option: :width: 250px
Straight Cut corner type.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_two-edges-quad-innervert-tri.png).
> Figure option: :width: 250px
*Create N-Gons* unchecked.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_two-edges-quad-fan2.png).
> Figure option: :width: 250px
Fan cut type.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_two-edges-quad-fan.png).
> Figure option: :width: 250px
*Create N-Gons* unchecked.

### Three Quad Edges

Section anchor. ^rst-2fcac5c3b7b7d841

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_three-edges.png).
> Figure option: :width: 250px
Three edges.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_three-edges-tri.png).
> Figure option: :width: 250px
*Create N-Gons* unchecked.

### Full Triangle

Section anchor. ^rst-bb6a60d29efc5225

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_three-edges-tri2.png).
> Figure option: :width: 250px
Full triangle.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_three-edges-tri-tri.png).
> Figure option: :width: 250px
*Create N-Gons* unchecked.

### Full Quad

Section anchor. ^rst-7615be02fec1b3d5

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_four-edges.png).
> Figure option: :width: 250px
Full quad.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_four-edges-tri.png).
> Figure option: :width: 250px
*Create N-Gons* unchecked.

### Multiple Cuts

Section anchor. ^rst-d92d1abc875cc94f

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_tri-multi.png).
> Figure option: :width: 250px
Triangle with two cuts.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_edge_subdivide_quad-multi.png).
> Figure option: :width: 250px
Quad with two cuts.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/edge/subdivide.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/edge/subdivide.html)
