---
title: "Capture Attribute Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/attribute/capture_attribute.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/capture_attribute.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/capture_attribute.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Capture Attribute
Reference anchor: `bpy.types.GeometryNodeCaptureAttribute`. ^rst-6472e3ef3121e4d8

# Capture Attribute Node

Section anchor. ^rst-f965018182dc8fb1

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCaptureAttribute.webp).
> Figure option: :align: right
> Figure option: :alt: Capture Attribute node.
The *Capture Attribute* node stores one or more fields on a geometry,
and outputs those same fields so they can be read by other nodes.

This storing and retrieving of a field can also be done with the
[Store Named Attribute Node](store_named_attribute.md)
and the [Named Attribute Node](../geometry/read/named_attribute.md)
respectively. The difference is that the *Capture Attribute* node creates
an [anonymous attribute](../attributes_reference.md#^rst-608b0d6fbba84fee), meaning there's no
need to specify a name and there's no clutter at the end.
This makes the node ideal for temporary data storage.

A common use case is saving information that would normally be lost while
converting geometry -- see the example below.

**Note**
The new attribute is only available in the geometry produced by this node.
It can't be read in the geometry of "sibling" or "upstream" nodes.

## Inputs

Section anchor. ^rst-958aa854ed29bc32

**Geometry**
Standard geometry input.

**Selection**
Boolean field indicating which elements are captured.

The captured fields are only evaluated for selected elements.
Unselected elements are assigned the default value for the corresponding data type

**Capture Items**
The fields to store. Inputs can be added by connecting another node's output
to this node's blank input, or by using the *Capture Items* list in the node's
*Properties* panel.

The inputs can be renamed by clicking them with **Ctrl-LMB** in the node
itself or in its *Capture Items* list. The latter also accepts double clicking.

## Properties

Section anchor. ^rst-7589a3792e5a971a

**Domain**
Which [attribute domain](../attributes_reference.md#^rst-61216617675fb2cb) to store the evaluated data on.

### Capture Items

Section anchor. ^rst-d855002e19fe4eea

**UI reference**
:Menu: **Sidebar → Node → Properties → Capture Items**
[ui-list-view](../../../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66) for adding, removing, reordering, and renaming the inputs of the node.

**Data Type**
The [data type](../attributes_reference.md#^rst-633b14f2afe27db7) of the selected input.

## Outputs

Section anchor. ^rst-91f4bf2ca68486f1

**Geometry**
Standard geometry output.

**Selection**
Passes through the evaluated *Selection* field.

This can be used by downstream nodes without evaluating the selection field again.

**Attribute**
The node has an attribute output for each of its field inputs.

## Example

Section anchor. ^rst-1d0bfd2bdce78362

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_attribute_capture-attribute_example.png).
The goal of this example is to turn a Curve into a tube-shaped mesh with pieces
cut away at regular intervals. At first, this seems straightforward: use the
[Curve to Mesh Node](../curve/operations/curve_to_mesh.md) to create the tube,
read from the [Spline Parameter Node](../curve/read/spline_parameter.md) to find
out where each tube vertex lies on the original curve, and do some math to decide
whether to delete the vertex.

This alone doesn't work, however: the *Spline Parameter* node calculates its outputs
on the fly, and it can only do so for curves. Once the curve has been converted
to a mesh, this node can no longer be used.

This is where the *Capture Attribute* node comes in: it can *store* the calculated
distance on each curve control point. The *Curve to Mesh* node then transfers these
numbers to the mesh vertices (as it does for any attribute). From there, the attribute
can be retrieved again by connecting to the same *Capture Attribute* node that stored it.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/capture_attribute.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/attribute/capture_attribute.html)
