---
title: "Points Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/point/points.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/points.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/points.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Points
Reference anchor: `bpy.types.GeometryNodePoints`. ^rst-a3b5b49d40709e7b

# Points Node

Section anchor. ^rst-93fe201db7d7aa6e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodePoints.webp).
> Figure option: :align: right
> Figure option: :alt: Points node.
The *Points* node generate a point cloud with positions and radii defined by
[fields](../fields.md).

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Count**
The number of points to create.

**Position**
The position of each generated point.

**Radius**
The [radius](../geometry/read/radius.md) of each point.

**Note**
Since the point cloud is created from scratch, the *Position* and *Radius* inputs can only depend on
the [index](../geometry/read/input_index.md) node. Regular input nodes like
the [position](../geometry/read/position.md) won't work.

## Outputs

Section anchor. ^rst-dd786ff9a6986d41

**Points**
Standard geometry output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/points.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/point/points.html)
