---
title: "Face Corner Angle Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/read/face_corner_angle.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/face_corner_angle.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/face_corner_angle.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Face Corner Angle
# Face Corner Angle Node

Section anchor. ^rst-0c37853b1c21616b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeFaceCornerAngle.webp).
> Figure option: :align: right
> Figure option: :alt: Face Corner Angle Node.
The *Face Corner Angle* node outputs geometric information about the angle at each face corner
of a mesh. It can be used to analyze the shape of polygons, detect sharp corners, or create
procedural effects based on corner geometry.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

This node has no inputs.

## Outputs

Section anchor. ^rst-90d4a89488536b1c

**Corner Angle**
The internal angle at each face corner, measured in radians.
For example, a right angle returns approximately `1.571`.

**Bisector**
A normalized vector pointing along the bisector of the corner angle,
halfway between the directions of the two connected edges.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/face_corner_angle.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/read/face_corner_angle.html)
