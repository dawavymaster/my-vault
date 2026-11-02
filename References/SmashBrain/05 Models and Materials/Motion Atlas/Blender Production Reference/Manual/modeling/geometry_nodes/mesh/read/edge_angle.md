---
title: "Edge Angle Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/read/edge_angle.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/edge_angle.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/edge_angle.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Edge Angle
Reference anchor: `bpy.types.GeometryNodeInputMeshEdgeAngle`. ^rst-a640e02b69d3325d

# Edge Angle Node

Section anchor. ^rst-0ad069bfdbce3b8a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeInputMeshEdgeAngle.webp).
> Figure option: :align: right
> Figure option: :alt: Edge Angle Node.
The *Edge Angle* node calculates the angle in radians between two faces that meet at an edge.
For the Face, Face Corner, and Point [domains](../../attributes_reference.md#^rst-61216617675fb2cb),
the node uses simple domain interpolation to move values from the mesh's edges.

**Note**
The output of this node depends on the density of the mesh. If there are more edges
closer together and the curvature of the mesh stays the same, the edge angle will
be different.

## Inputs

Section anchor. ^rst-45e3479462aab11c

This node has no inputs.

## Outputs

Section anchor. ^rst-0bd61353978ea2af

**Unsigned Angle**
The shortest angle in radians between two faces where they meet at an edge.
The range of the data is from zero to PI. Flat edges and [Non-manifold](../../../../glossary/index.md#^rst-7e4ad345ea173bd9)
edges have an angle of zero. An edge between two faces completely folded
back on each other has an angle of PI, or 180 degrees.

**Tip**
Computing this value is slightly faster than the signed angle, so if there is no need to distinguish
between convex and concave angles, using this value can provide a performance improvement.

**Signed Angle**
The signed angle in radians between two faces where they meet at an edge. Flat edges
and Non-manifold edges have an angle of zero. Concave angles are positive and convex
angles are negative.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/edge_angle.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/read/edge_angle.html)
