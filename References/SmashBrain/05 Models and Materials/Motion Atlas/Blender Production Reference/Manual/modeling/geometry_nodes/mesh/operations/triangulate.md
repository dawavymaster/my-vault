---
title: "Triangulate Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/operations/triangulate.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/triangulate.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/triangulate.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Triangulate
Reference anchor: `bpy.types.GeometryNodeTriangulate`. ^rst-d702939fe104218d

# Triangulate Node

Section anchor. ^rst-557585b480ded08c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeTriangulate.webp).
> Figure option: :align: right
> Figure option: :alt: Triangulate Node.
The *Triangulate* node converts all faces in a mesh (quads and n-gons) to triangular faces.
It functions the same as the [Triangulate](../../../meshes/editing/face/triangulate_faces.md#^rst-8b9bfa80374ab98b) tool in Edit Mode.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Mesh**
Standard geometry input.

**Selection**
A standard Boolean selection input to determine which faces will be triangulated.

**Quad Method**
**:Beauty:**
Split the quads in nice triangles, slower method.
**:Fixed:**
Split the quads on their 1st and 3rd vertices.
**:Fixed Alternate:**
Split the quads on their 2nd and 4th vertices.
**:Shortest Diagonal:**
Split the quads along their shortest diagonal.
**:Longest Diagonal:**
Split the quads along their longest diagonal. This is the preferred mode for cloth simulations.

**N-gon Method**
**:Beauty:**
Arrange the new triangles nicely, slower method.
**:Clip:**
Split n-gons using an ear-clipping algorithm
(the same method of tessellation used for viewport display).

## Outputs

Section anchor. ^rst-6d41f437e423d226

**Mesh**
Standard geometry output.

## Example

Section anchor. ^rst-ffe2761295d434c8

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_triangulate_before.png).
> Figure option: :width: 320px
Mesh before triangulation.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_triangulate_after.png).
> Figure option: :width: 320px
Mesh after triangulation.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/triangulate.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/operations/triangulate.html)
