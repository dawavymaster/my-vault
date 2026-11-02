---
title: "Geometry to Instance Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/geometry_to_instance.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/geometry_to_instance.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/geometry_to_instance.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Geometry to Instance
Reference anchor: `bpy.types.GeometryNodeGeometryToInstance`. ^rst-33cafc26263eda18

# Geometry to Instance Node

Section anchor. ^rst-7e2ef38dd4971664

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGeometryToInstance.webp).
> Figure option: :align: right
> Figure option: :alt: Geometry to Instance node.
The *Geometry to Instance* node turns every connected input geometry into an instance.
Visually, the node has a similar result as the [Join Geometry Node](join_geometry.md),
but it outputs the result as separate instances instead. The geometry data itself isn't actually
joined.

The node can be used in combination with the *Pick Instances* option in the
[Instance on Points Node](../instances/instance_on_points.md), as a way to pick
between geometry generated in the node tree (as opposed to picking from separate
instances from the [Collection Info Node](../input/scene/collection_info.md), for example).

**Tip**
This node can be much faster than the join geometry node when the inputs are large geometries.
This is because the join geometry node must actually create a larger mesh, or a larger curve.
Even though the operation is simple, just creating a large mesh can have a significant cost.
This node can be better, because instead of merging large geometries, it just groups them
together as instances.

## Inputs

Section anchor. ^rst-033d7eab8909de58

**Geometry**
Geometry that will be joined. Multiple inputs are allowed.
When the node is muted, only the first link will be passed through.

## Output

Section anchor. ^rst-79b8cb87e8761a0e

**Geometry**
Standard geometry output.

## Examples

Section anchor. ^rst-14556482dca140c6

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_geometry_geometry-to-instance_instance.png).
> Figure option: :align: center
The node used in combination with the [Instance on Points Node](../instances/instance_on_points.md)
to choose between multiple primitives for instancing.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/geometry_to_instance.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/geometry_to_instance.html)
