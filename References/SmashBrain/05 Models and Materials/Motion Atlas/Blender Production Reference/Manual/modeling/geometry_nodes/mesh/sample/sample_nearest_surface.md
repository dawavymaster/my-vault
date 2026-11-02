---
title: "Sample Nearest Surface Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/sample/sample_nearest_surface.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/sample/sample_nearest_surface.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/sample/sample_nearest_surface.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Sample Nearest Surface
Reference anchor: `bpy.types.GeometryNodeSampleNearestSurface`. ^rst-6d2bcabe3a4d2fd2

# Sample Nearest Surface Node

Section anchor. ^rst-c7cd5f1b1e22a77a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSampleNearestSurface.webp).
> Figure option: :align: center
> Figure option: :alt: Sample Nearest Surface node.
The *Sample Nearest Surface* node finds values at the closest points on
the surface of a source mesh geometry. Non-face attributes are interpolated
across the surface.

This node is similar to the [Geometry Proximity Node](../../geometry/sample/geometry_proximity.md),
but it gives the value of any attribute at the closest surface point, not just its position.

**Warning**
Because the node samples the *surface* of a mesh rather than its edges or vertices,
values from loose points and edges are ignored.

## Inputs

Section anchor. ^rst-e74ada6439f09ea8

**Mesh**
The geometry to retrieve the attribute from.

**Value**
A field to evaluate on the *Source* geometry for use with the transfer method.

**Group ID**
Is evaluated on the face domain and splits the input mesh into multiple parts, each with its own id.

**Sample Position**
The position to start from when finding the closest location on the target mesh.
By default, this is the same as if the [Position Node](../../geometry/read/position.md) was connected.

**Sample Group ID**
Determines in which group the closest nearest surface is detected.

## Properties

Section anchor. ^rst-8e4dac70df97ff64

**Data Type**
The [data type](../../attributes_reference.md#^rst-633b14f2afe27db7) to use for the retrieved values.

## Outputs

Section anchor. ^rst-43e488fb80f063ff

**Value**
The data retrieved and interpolated from the *Source* geometry, mapped based on the node's settings and inputs.

**Is Valid**
Whether the sampling was successful. It can fail when the sampled group is empty.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/sample/sample_nearest_surface.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/sample/sample_nearest_surface.html)
