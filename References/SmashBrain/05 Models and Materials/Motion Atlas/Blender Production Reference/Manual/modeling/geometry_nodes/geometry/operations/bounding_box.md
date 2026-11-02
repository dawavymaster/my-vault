---
title: "Bounding Box Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/operations/bounding_box.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/bounding_box.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/bounding_box.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Bounding Box
Reference anchor: `bpy.types.GeometryNodeBoundBox`. ^rst-2cd1f0ddf7bce80f

# Bounding Box Node

Section anchor. ^rst-3c5c7a605690a638

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeBoundBox.webp).
> Figure option: :align: right
> Figure option: :alt: Bounding Box node.
The *Bounding Box* node creates a box mesh with the minimum volume that encapsulates
the geometry of the input. The node also can output the vector positions of the bounding dimensions.

The mesh output and the *Min* and *Max* outputs do not take instances into account. Instead,
for instanced geometry, a bounding box is computed for each instance rather than the whole geometry.
To compute the bounding box including the instances,
a [Realize Instances Node](../../instances/realize_instances.md) can be used.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Geometry**
Standard geometry input.

**Use Radius**
For curves, point clouds, and Grease Pencil objects,
include the `radius` attribute when calculating the bounds.

## Outputs

Section anchor. ^rst-9327edf4fa2dc434

**Bounding Box**
The resulting box that encapsulate the input geometry.

**Min**
The coordinates corresponding to the box's -X, -Y, -Z position values,
i.e. how far the box extends in each of the negative axes directions.

**Max**
The coordinates corresponding to the box's +X, +Y, +Z position values,
i.e. how far the box extends in each of the positive axes directions.

## Example

Section anchor. ^rst-e2b0529853aa2d27

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_geometry_bounding-box_example.png).
Bounding Box node used to create a box that encapsulates the geometry of the monkey mesh.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/bounding_box.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/operations/bounding_box.html)
