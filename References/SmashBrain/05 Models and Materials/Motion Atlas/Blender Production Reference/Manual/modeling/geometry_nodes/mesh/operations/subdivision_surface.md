---
title: "Subdivision Surface Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/operations/subdivision_surface.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/subdivision_surface.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/subdivision_surface.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Subdivision Surface
Reference anchor: `bpy.types.GeometryNodeSubdivisionSurface`. ^rst-ea2cf639956ef6c4

# Subdivision Surface Node

Section anchor. ^rst-fbb67469bdae95b9

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSubdivisionSurface.webp).
> Figure option: :align: right
> Figure option: :alt: Subdivision Surface Node.
The *Subdivision Surface* node adds new faces to mesh geometry using a Catmull-Clark subdivision method.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Mesh**
Standard geometry input.

**Level**
The number of subdivisions to apply to the input geometry.

**Edge Crease**
Controls how smooth edges should be with [modifiers-generate-subsurf-creases](../../../modifiers/generate/subdivision_surface.md#^rst-ebe3ea9d3affa54c).

**Vertex Crease**
Controls how much the subdivision surface should be pulled towards the vertex.
Similar to edge creases, but allows individual vertices to be creased.

**Limit Surface**
Places vertices at the surface that would be produced with infinite
levels of subdivision (smoothest possible shape).

**UV Smooth**
Controls how subdivision smoothing is applied to UVs.

- :None: UVs remain unchanged.
- :Keep Corners: UV islands are smoothed, but their boundary remain unchanged.
**:Keep Corners, Junctions:**
UVs are smoothed, corners on discontinuous boundary and junctions of three or more regions are kept sharp.
**:Keep Corners, Junctions, Concave:**
UVs are smoothed, corners on discontinuous boundary,
junctions of three or more regions and darts and concave corners are kept sharp.
- :Keep Boundaries: UVs are smoothed, boundaries are kept sharp.
- :All: UVs and their boundaries are smoothed.

**Boundary Smooth**
Controls how open boundaries (and corners) are smoothed.

- :All: Smooth boundaries, including corners.
- :Keep Corners: Smooth boundaries, but corners are kept sharp.

## Outputs

Section anchor. ^rst-b3ebc2cd1c4bb34a

**Mesh**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/subdivision_surface.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/operations/subdivision_surface.html)
