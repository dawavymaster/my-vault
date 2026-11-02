---
title: "For Each Geometry Element Zone"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/for_each_geometry_zone.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/for_each_geometry_zone.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/for_each_geometry_zone.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; For Each Element
Reference anchor: `bpy.types.GeometryNodeForEachGeometryElementInput`. ^rst-efaa86a9a16f6e9f

Reference anchor: `bpy.types.GeometryNodeForEachGeometryElementOutput`. ^rst-5d20579e5abf4883

# For Each Geometry Element Zone

Section anchor. ^rst-beaf919fcd1fb14b

This zone type allows executing nodes for each element of a geometry. For example, the nodes can process
every face of a mesh, or every instance.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_foreach_geometry_element_zone.png).
> Figure option: :align: center
The *For Each Element* zone.

The zone is ideal for tasks that generate large or complex geometry for every element of an input geometry.
For example, generating a unique tree for every input curve, or a unique building on every input face.

The zone makes less sense for processing small amounts of geometry. In that case (for example each of a character's
hairs separately) it will likely **always be slower** than working on fewer larger geometries. The additional
flexibility from processing each element separately comes at the cost that Blender can't optimize the operation
as well. For node groups that need to handle lots of geometry elements, it's recommended to design the node setup
so that iteration over tiny sub-geometries is not required.

## Inputs

Section anchor. ^rst-fdc0005dfe786d91

**Geometry**
Geometry whose elements are iterated over.

**Selection**
Which subset of the chosen *Domain* to process.

**Index**
Index of the element in the source geometry. Note that the same index can occur more than
once when iterating over multiple geometry component types at once.

**Element**
The input geometry is split up into a separate geometry for each element.
This is the single element geometry for the current iteration. This is not available
for the *Face Corner* domain, since face corners cannot exist without their face.

**Note**
It can be quite inefficient to split up large geometries into many small elements.
Because this output isn't computed if it's not used in the node graph, not using it
will typically improve performance.

## Properties

Section anchor. ^rst-58b9894b10877842

**Domain**
Which [attribute domain](../attributes_reference.md#^rst-61216617675fb2cb) to process.

**Inspection Index**
Geometry element index that is used by inspection features like the [Viewer Node](../output/viewer.md)
or [socket inspection](../inspection.md).

## Outputs

Section anchor. ^rst-c47945b425b90fb2

The *Main Geometry* outputs create attributes on the "main" output geometry (the first output).
Every single value on the inside of the zone becomes a value of the attribute at the current index.

The outputs in the *Generated* panel, including the default *Geometry* output are joined together from the
geometry generated from each element. Any non-geometry type below a specific geometry in this list will output
as an [anonymous attribute](../attributes_reference.md#^rst-608b0d6fbba84fee) on that joined geometry (and not the others).
Attributes from the zone's input geometry are also propagated to these geometry outputs.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/for_each_geometry_zone.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/for_each_geometry_zone.html)
