---
title: "Instance Bounds Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/instances/instance_bounds.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/instance_bounds.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/instance_bounds.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Instance Bounds
Reference anchor: `bpy.types.GeometryNodeInputInstanceBounds`. ^rst-82bdbfb84de68411

# Instance Bounds Node

Section anchor. ^rst-2a02909557b4b06e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeInputInstanceBounds.webp).
> Figure option: :align: right
> Figure option: :alt: Instance Bounds node.
The *Instance Bounds* node outputs the axis-aligned bounding box of each instance in the input geometry.
This can be used to determine the spatial extent of instances,
for example, to position or scale objects based on their size.

**Note**
Only top-level instances are considered; the bounds do not include nested instances inside the instance geometry.
This avoids the performance cost of realizing nested instances for accurate bounds.

See [geometry-nodes_nested-instancing](../instances.md#^rst-a31d70c082d89af0) for more information.

## Inputs

Section anchor. ^rst-da0f922a9edd5595

**Use Radius**
For curves, point clouds, and Grease Pencil geometries,
take the radius attribute into account when computing the bounds.

## Outputs

Section anchor. ^rst-9327edf4fa2dc434

**Min**
The minimum corner of the bounding box for each instance, in local space.

**Max**
The maximum corner of the bounding box for each instance, in local space.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/instance_bounds.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/instances/instance_bounds.html)
