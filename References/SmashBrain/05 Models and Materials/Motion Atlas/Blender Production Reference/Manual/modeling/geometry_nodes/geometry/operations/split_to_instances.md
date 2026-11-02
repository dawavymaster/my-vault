---
title: "Split To Instances Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/operations/split_to_instances.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/split_to_instances.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/split_to_instances.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Split To Instances
Reference anchor: `bpy.types.GeometryNodeSplitToInstances`. ^rst-3e6f1d22a84e1ba5

# Split To Instances Node

Section anchor. ^rst-ba96f03dfecff4eb

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSplitToInstances.webp).
> Figure option: :align: right
> Figure option: :alt: Split to Instance node.
Splits a selection of geometry elements (such as faces) into groups,
then turns each group into an [instance](../../instances.md).

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Geometry**
Standard geometry input.

**Selection**
Boolean field indicating which geometry elements to include.

**Group ID**
Integer field indicating which group each element belongs to. Elements with the
same ID will be moved into the same output instance.

## Properties

Section anchor. ^rst-cc94cb0e8a22d7be

**Domain**
The type of geometry to extract and split.
This is also the domain on which the *Selection* and *Group ID* fields are evaluated.

**:Point:**
Points, spline control points, and vertices.
**:Edge:**
Mesh edges.
**:Face:**
Mesh faces.
**:Spline:**
Curve splines.
**:Instance:**
Top-level instances. Realized instances are ignored.
**:Layer:**
Grease Pencil layers.

**Note**
Geometry that doesn't match the selected domain will be removed.
For example, if you choose *Edge*, any faces, splines, and instances in the input
geometry will be lost.

## Output

Section anchor. ^rst-097b01de2efdeb02

**Instances**
The instances containing the grouped geometry elements.

**Group ID**
Group ID of each instance.

## Examples

Section anchor. ^rst-c51806218284e352

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_geometry_split-to-instances_example.png).
> Figure option: :align: center
In the example above, we start with a grid of 1000x1000 square faces serving as "pixels."
Then, we group these faces into patches by assigning them a group ID sampled from a Voronoi texture,
and move each resulting instance by a random amount along the Z axis.

Note that, because the texture outputs floating point values between 0 and 1 while the group ID
is an integer, all the values would be rounded to 0 or 1 and we would only get two groups.
To get more variation, we multiply the texture value by 1000.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/split_to_instances.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/operations/split_to_instances.html)
