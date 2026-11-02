---
title: "Cone Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/primitives/cone.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/primitives/cone.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/primitives/cone.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Cone
Reference anchor: `bpy.types.GeometryNodeMeshCone`. ^rst-2e912ae9ec8df3a3

# Cone Node

Section anchor. ^rst-311b91602e99de55

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeMeshCone.webp).
> Figure option: :align: right
> Figure option: :alt: Cone node.
Generates a cone mesh that is optionally truncated.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Vertices**
Number of vertices in the top and/or bottom circle of the cone.
No geometry is generated if the number is below three.

**Side Segments**
Number of vertically stacked face loops that make up the cone's sides.
Increasing this will add horizontal cuts.
No geometry is generated if the number is below one.

**Fill Segments**
Number of concentric rings in the top and/or bottom.
No geometry is generated if the number is below one.

**Radius Top**
The radius of the cone's top circle.
If this is zero, the circle is reduced to a single vertex.

**Radius Bottom**
Same as *Radius Top* but for the bottom circle.

**Depth**
Height of the generated cone.

**Note**
If the top and bottom radii are both zero, this node will output a single line.

## Properties

Section anchor. ^rst-92d55eba732acce3

**Fill Type**
How the circles at the top and bottom are filled with faces when their radius is larger than zero.

- :None: Do not fill the circles.
- :N-Gon: Fill the innermost circles with a single face.
- :Triangles: Fill the innermost circles with triangles connected to a vertex in the center.

## Outputs

Section anchor. ^rst-7bb5cd4d1df8b1e3

**Mesh**
Standard geometry output.

**Top**
A boolean field with a selection of the faces on the top of the cone. If the *Fill Type*
is set to *None*, this will be a selection of the top edges instead. If *Radius Top*
is zero, this will be a selection of the top vertex.

**Side**
A boolean field with a selection of the faces on the side of the cone.

**Bottom**
A boolean field with a selection of the faces on the bottom of the cone. If the *Fill Type*
is set to *None*, this will be a selection of the bottom edges instead. If *Radius Bottom*
is zero, this will be a selection of the bottom vertex.

**UV Map**
The default UV coordinate of each face corner. This can be connected to the
[Store Named Attribute Node](../../attribute/store_named_attribute.md) for populating a [UV Map](../../../../glossary/index.md#^rst-41c43d8f0e1a0e27).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/primitives/cone.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/primitives/cone.html)
