---
title: "Mesh Circle Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/primitives/mesh_circle.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/primitives/mesh_circle.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/primitives/mesh_circle.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Mesh Circle
Reference anchor: `bpy.types.GeometryNodeMeshCircle`. ^rst-c5d2924113645ca8

# Mesh Circle Node

Section anchor. ^rst-fb068f4297e0d0ab

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeMeshCircle.webp).
> Figure option: :align: right
> Figure option: :alt: Mesh Circle Node.
The *Mesh Circle* node generates a circular ring of edges that is optionally filled with faces.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Vertices**
Number of vertices on the circle.
No geometry is generated when the number is below three.

**Radius**
Distance of the vertices from the origin.

## Properties

Section anchor. ^rst-d6a311b102b2073b

**Fill Type**
How the circle is filled with faces.

- :None: Output just the edge ring without any faces.
- :N-Gon: Fill the circle with a single face.
- :Triangles: Fill the circle with triangles connected to a new vertex at the origin.

## Outputs

Section anchor. ^rst-cbd295bca3cd25dc

**Mesh**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/primitives/mesh_circle.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/primitives/mesh_circle.html)
