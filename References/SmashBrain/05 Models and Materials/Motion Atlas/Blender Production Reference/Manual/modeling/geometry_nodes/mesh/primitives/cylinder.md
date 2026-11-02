---
title: "Cylinder Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/primitives/cylinder.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/primitives/cylinder.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/primitives/cylinder.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Cylinder
Reference anchor: `bpy.types.GeometryNodeMeshCylinder`. ^rst-cabd31eb56550971

# Cylinder Node

Section anchor. ^rst-449cd60db4f17bbd

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeMeshCylinder.webp).
> Figure option: :align: right
> Figure option: :alt: Cylinder node.
The *Cylinder* node generates a cylinder mesh.
It is similar to the Cone node but always uses the same radius for the circles at the top and bottom.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Vertices**
Number of vertices on the circle at the top and bottom.
No geometry is generated if the number is below three.

**Side Segments**
Number of edges running vertically along the side of the cone.
No geometry is generated if the number is below one.

**Fill Segments**
Number of concentric rings used to fill the round faces at the top and bottom.
No geometry is generated if the number is below one.

**Radius**
Distance of the vertices from the Z axis.
If this is zero, the output will be a single line.

**Depth**
Height of the cylinder.

## Properties

Section anchor. ^rst-a33b34c065249ebd

**Fill Type**
How the circles at the top and bottom are filled with faces when their radius is larger than zero.

- :None: Do not fill the circles.
- :N-Gon: Fill the innermost segment of the circles with a single face.
- :Triangles: Fill the innermost segment of the circles with triangles connected to a new vertex on the Z axis.

## Outputs

Section anchor. ^rst-348f796e7ce17104

**Mesh**
Standard geometry output.

**Top**
A boolean attribute field with a selection of the faces on the top of the cylinder. If the *Fill Type*
property is *None*, then this will be a selection of the top edges instead. If the *Radius* is
zero, this will be a selection of the top point.

**Side**
A boolean attribute field with a selection of the faces on the side of the cylinder.

**Bottom**
This is the same as the *Top* selection output, but on the bottom side of the geometry instead.

**UV Map**
A 2D vector representing the default X/Y coordinates of the [UV Map](../../../../glossary/index.md#^rst-41c43d8f0e1a0e27) for the primitive's shape.
This can be connected to the [Store Named Attribute Node](../../attribute/store_named_attribute.md),
to be used once the Geometry Nodes Modifier get applied.
The UV map must be stored on the face corner in order to be accessed.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/primitives/cylinder.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/primitives/cylinder.html)
