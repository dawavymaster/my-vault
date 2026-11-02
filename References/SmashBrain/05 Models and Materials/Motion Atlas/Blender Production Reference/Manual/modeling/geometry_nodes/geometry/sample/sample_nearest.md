---
title: "Sample Nearest Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/sample/sample_nearest.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/sample/sample_nearest.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/sample/sample_nearest.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Sample Nearest
Reference anchor: `bpy.types.GeometryNodeSampleNearest`. ^rst-c9ad1d752c5cb4f8

# Sample Nearest Node

Section anchor. ^rst-79ea2fde566cb69b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSampleNearest.webp).
> Figure option: :align: center
> Figure option: :alt: Sample Nearest node.
The *Sample Nearest* node retrieves the [index](../read/input_index.md)
of the geometry element in its input geometry that is closest to the input position.

This node is similar to the [Geometry Proximity Node](geometry_proximity.md),
but it outputs the index of the closest element instead of its distance from the current location.

**Tip**
If you want to find nearest to each point in same geometry, its better to use
the [Index of Nearest](index_of_nearest.md) node.

## Inputs

Section anchor. ^rst-da0f922a9edd5595

**Geometry**
The geometry to sample.

**Note**
This node only supports point cloud and mesh inputs.

**Sample Position**
The position to start from when finding the closest location on the target geometry.
By default, this is the same as if the [Position Node](../read/position.md) was connected.

## Properties

Section anchor. ^rst-a33b34c065249ebd

**Domain**
The [attribute domain](../../attributes_reference.md#^rst-61216617675fb2cb) to consider the distance from.

## Outputs

Section anchor. ^rst-bf8c7535ad208cb9

**Index**
The [index](../read/input_index.md) of the closest geometry element of the
chosen domain. For the *Face Corner* domain this is defined to be the closest corner on the closest face.

## Examples

Section anchor. ^rst-256c770cfa59f84a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_sample_nearest-example.png).
> Figure option: :align: center
Combining this node with the [Sample Index Node](sample_index.md) gives a setup that
can retrieve the closest attribute value from another geometry. This is the same behavior as the
*Transfer Attribute* node in versions of Blender before 3.4.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/sample/sample_nearest.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/sample/sample_nearest.html)
