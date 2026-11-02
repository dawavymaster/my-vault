---
title: "Convex Hull Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/operations/convex_hull.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/convex_hull.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/convex_hull.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Convex Hull
Reference anchor: `bpy.types.GeometryNodeConvexHull`. ^rst-39f5d9849242659e

# Convex Hull Node

Section anchor. ^rst-b673c2db47838784

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeConvexHull.webp).
> Figure option: :alt: Convex Hull node.
The *Convex Hull* node outputs a convex mesh that is enclosing all points in the input geometry.

**Note**
When the node is used on a geometry with instances, the algorithm will run once per instance,
resulting in many convex hull meshes in the instance geometries. The *Realize Instances* node can
be used to get a convex hull of an entire geometry.

**Important**
Volumes are not supported by this node, and attributes are not automatically transferred to the result.

**Note**
This node is affected by the limitations of floating point precision. If points are too close together,
they may be merged in the result mesh.

## Inputs

Section anchor. ^rst-d333af2103d4d175

**Geometry**
Standard geometry input.

## Outputs

Section anchor. ^rst-dd786ff9a6986d41

**Convex Hull**
Mesh that encloses all points in the input.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/convex_hull.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/operations/convex_hull.html)
