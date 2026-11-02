---
title: "Fields"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/fields.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/fields.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/fields.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Fields
# Fields

Section anchor. ^rst-2cd7dcd9748843d8

Fundamentally, a field is a function: a set of instructions that can transform an arbitrary number
of inputs into a single output. A field's result can then be calculated many times with different input data.
They are used all over geometry nodes to allow calculations that have different results
for every element (mesh vertices, faces, etc.).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_fields_title.png).
> Figure option: :align: center
A field input to a node.

For example, in the figure above, the field connected to the "Set Position" node
depends on two inputs, [Position](geometry/read/position.md) and
[Index](geometry/read/input_index.md), and transforms them into
a vector using a single instruction.

## Field Visualization

Section anchor. ^rst-6a731d20161125ff

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_fields_visualization.webp).
> Figure option: :align: center
If a node connection is coming from a field socket, it will be drawn as a dashed line.
Otherwise, it will be drawn as a solid line instead.

If you make the mistake of connecting a non-field socket to a field socket,
the connection will be drawn as a solid red line indicating that there is an error.

**Tip**
Often it is desired to extract a single value from a field. While it doesn't
make sense conceptually to simply change a field into a single value,
the [Sample Index Node](geometry/sample/sample_index.md) or the
[Attribute Statistic Node](attribute/attribute_statistic.md) can
be used to retrieve a single value from a field evaluated on a geometry.

Reference anchor: `field-node-types`. ^rst-904087017321c736

## Node Types

Section anchor. ^rst-c54dcad52f4d6ccc

Nodes can be separated into two categories: data flow nodes that usually pass geometry,
and field nodes that operate on data per-element. Field nodes can be input nodes that
bring geometry data into the node tree, or function nodes that operate on that data.

### Data Flow Nodes

Section anchor. ^rst-28f1681522e7d7ea

Nodes with a geometry input and a geometry output will almost always be data flow nodes.
Meaning that they actually change geometry data that will be outputted from the Geometry Nodes modifier.

### Function Nodes

Section anchor. ^rst-294cc51e47d0d077

Nodes with diamond socket inputs and outputs are field nodes, and resemble the instructions
that will be evaluated by data flow nodes. Examples of function nodes are the math nodes
and also more complex nodes like the [Geometry Proximity Node](geometry/sample/geometry_proximity.md).

### Input Nodes

Section anchor. ^rst-36ddc752863f9f60

Input nodes provide data to the field evaluation process. By themselves, they mean nothing; they
must be evaluated within the context of a data flow node (geometry) to actually output a value.
Examples of input nodes are the built-in attribute input nodes like
[Position](geometry/read/position.md) and
[ID](geometry/read/id.md), but also selection nodes like
[Endpoint Selection](curve/read/endpoint_selection.md).

Field inputs may also come from other nodes that process geometry like
the [Distribute Points on Faces](point/distribute_points_on_faces.md),
in the form of [anonymous-attributes](attributes_reference.md#^rst-608b0d6fbba84fee).

Reference anchor: `field-context`. ^rst-8964fda5f16e3bd1

## Field Context

Section anchor. ^rst-3656f7c5b18a1039

All field nodes work in the context of the data flow node they are connected to.
The context usually consists of a geometry component type and an attribute domain,
so it determines what data is retrieved from input nodes.

One common misunderstanding is that the same field node tree used in multiple places will
output the same data. This is not necessarily true, because the field node tree will be evaluated
for every data flow node, potentially retrieving data from a different or changed geometry.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_fields_flow-1.png).
> Figure option: :align: center
Here, the [Set Position](geometry/write/set_position.md) node's
input field is evaluated once. To evaluate the field, the node traverses
backwards to retrieve the inputs from the field input nodes.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_fields_flow-2.png).
> Figure option: :align: center
When a second Set Position node is added, the same field node tree is evaluated twice, once for each data flow node.
At the second Set Position node, the results will be different since its geometry input will already have
the changed position from the first node.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_fields_flow-3.png).
> Figure option: :align: center
However, often it's necessary to use the same field values even after changing the geometry.
The [Capture Attribute Node](attribute/capture_attribute.md) evaluates a field, copying
the result to an [anonymous attribute](attributes_reference.md#^rst-608b0d6fbba84fee) on the geometry.

Here, a Capture Attribute node stores a copy of the initial position.
Notice that evaluating the field input of the Capture Attribute node is an entirely
different step. Later on, the input fields to the Set Position nodes don't use
the actual position, but the anonymous attribute copy of it.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/fields.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/fields.html)
