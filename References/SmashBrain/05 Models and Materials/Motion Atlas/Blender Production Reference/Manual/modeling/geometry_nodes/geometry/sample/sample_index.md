---
title: "Sample Index Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/sample/sample_index.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/sample/sample_index.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/sample/sample_index.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Sample Index
Reference anchor: `bpy.types.GeometryNodeSampleIndex`. ^rst-2610001cfbd4af84

# Sample Index Node

Section anchor. ^rst-f27bbb641a3b7bb7

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSampleIndex.webp).
> Figure option: :align: center
> Figure option: :alt: Sample Index node.
The *Sample Index* node retrieves values from a source geometry at a specific index.

**Tip**
If the *Geometry* used for the input is the same as the geometry from the [field context](../../fields.md#^rst-8964fda5f16e3bd1),
this node is equivalent to the [Evaluate at Index Node](../../utilities/field/evaluate_at_index.md). Using that node
is usually preferable since avoiding the geometry socket makes the whole setup easier to use in other situations
and share.

**Tip**
The Point domain is shared by different components (Mesh, Point Cloud, Curve).
This node simply samples the *Value* from the first non-empty component,
checked in the order: Mesh, Point Cloud, Curve.
The [Separate Components Node](../operations/separate_components.md) can be used to sample directly from a
specific component.

## Inputs

Section anchor. ^rst-84f809ce266185ae

**Geometry**
The geometry to retrieve the attribute from.

**Value**
A field to evaluate on the source *Geometry*. The values are then retrieved from specific
indices for the output.

**Index**
Which index to use when retrieving the data from the input *Value* field. Any index can be
connected, resulting in a "shuffling" of the values.

## Properties

Section anchor. ^rst-8e4dac70df97ff64

**Data Type**
The [data type](../../attributes_reference.md#^rst-633b14f2afe27db7) to use for the retrieved values.

**Domain**
The [attribute domain](../../attributes_reference.md#^rst-61216617675fb2cb) that the attribute is transferred from, or in other words,
the domain used to evaluate the *Attribute* input. For example, it is possible to transfer data from the
faces of one geometry to the points of another.

**Clamp**
Clamp the indices to the size of the attribute domain instead of outputting a default value for invalid indices.

## Outputs

Section anchor. ^rst-17883f0f15f40024

**Value**
The data retrieved from the source *Geometry* input.

## Examples

Section anchor. ^rst-b8a36817713ed99b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_sample_index-example.png).
> Figure option: :align: center
Here the node is used to copy the positions of one object to another. This recreates the behavior of the
*Transfer Attribute* node from Blender versions before 3.4. This works best when their geometries have
the same number of points and the same [Topology](../../../../glossary/index.md#^rst-a13647197eb7cb70).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/sample/sample_index.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/sample/sample_index.html)
