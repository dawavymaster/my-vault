---
title: "Mesh Line Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/primitives/mesh_line.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/primitives/mesh_line.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/primitives/mesh_line.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Mesh Line
Reference anchor: `bpy.types.GeometryNodeMeshLine`. ^rst-abf5aa29d9ebd457

# Mesh Line Node

Section anchor. ^rst-6dc2a294b6ff26b2

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeMeshLine.webp).
> Figure option: :align: right
> Figure option: :alt: Mesh Line Node.
The *Mesh Line* node generates vertices in a line and connects them with edges.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Count**
Number of vertices on the line.

**Resolution**
Length of individual edges.
The node tries to fit as many vertices as possible between the start and end point.
The exact end point might not be hit.
This is only available when the mode is set to *End Points* and the count mode is set to *Resolution*.

**Start Location**
Position of the first vertex.

**Offset**
Controls the direction of the line and distance between the vertices.
This is only available when the mode is set to *Offset*.

**End Location**
Position of the last vertex.
This is only available when the mode is set to *End Points*.

## Properties

Section anchor. ^rst-a33b34c065249ebd

**Mode**
Inputs to use to control the line.

- :Offset: Specify the offset from one vertex to the next.
- :End Points: Specify the start and end point of the line.

**Count Mode**
Determines how the number of vertices is chosen.
This is only available when the mode is set to *End Points*.

- :Count: Specify the total number of vertices.
- :Resolution: Specify the distance between vertices.

## Outputs

Section anchor. ^rst-e6899a0e2436ac9b

**Mesh**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/primitives/mesh_line.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/primitives/mesh_line.html)
