---
title: "Mesh Bevel Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/operations/mesh_bevel.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/mesh_bevel.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/mesh_bevel.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Mesh Bevel
Reference anchor: `bpy.types.GeometryNodeMeshBevel`. ^rst-2cb44dd9b781c723

# Mesh Bevel Node

Section anchor. ^rst-f30178f1074e48e0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeMeshBevel.webp).
> Figure option: :align: right
> Figure option: :alt: Mesh Bevel node.
The *Mesh Bevel Node* allows you to bevel edges or vertices of a Mesh geometry.
This node is very similar to the [Bevel modifier](../../../modifiers/generate/bevel.md) but
with some differences to fit better with the Geometry Nodes way of doing things.
Some modifier options are omitted because they can be done with external helper node groups.

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Mesh**
Standard mesh input.

**Selection**
A selection of which edges to bevel (if Affect Kind is Edges)
or which vertices to bevel (if Affect Kind is Vertices).

**Affect Kind**
**:Edges:**
Selected edges will be beveled.

**Note**
Only manifold edges (i.e., those attached to exactly two faces) will be beveled.

**:Vertices:**
Selected vertices will be beveled.

**Start Left Offset**
The perpendicular offset into the left face of the beveled edge where the left side of the bevel starts.
The left face is the one on your left if you stand on the edge's origin, on the positive face normal side.
Available when edge beveling.

**Start Right Offset**
Similar to Start Left Offset, but for the start of the right side of the edge bevel.
Available when edge beveling.

**End Left Offset**
Similar to the Start Left Offset, but for the end of the left side of the edge bevel.
Available when edge beveling.

**End Right Offset**
Similar to the Start Left Offset, but for the end of the right side of the edge bevel.
Available when edge beveling.

**Offset**
The amount to slide along an edge away from a beveled vertex. Available when vertex beveling.

**Miter**
A selection of which beveled edges should get a miter connection between it and
the next counter-clockwise beveled edge attached to its vertex (at each end).

**Note**
In the bevel modifier, there is a choice between *Sharp*, *Arc*, and *Patch* miters,
with separate choices for *inner* and *outer* miters, and these choices apply globally.
In this bevel node, all inner miters, if selected, are *Arc*,
and all outer miters, if selected, are *Patch*.

**Spread**
The amount used to spread vertices apart, on inner miters.

**Segments**
The number of edge loops added along a beveled edge's face (if edge beveling),
or the number of vertices added on the lines between edges (if vertex beveling).

**Shape**
The shape of the bevel, from concave to convex. It has no effect if Segments is less than 2.

**Profile**
This input, when attached to a curve, says to use the curve instead of concave or convex
shape that is usually used on edge bevels.
The curve should be in the XY plane (i.e., z=0), and should go from (x=0,y=1) to (x=1,y=0).
The curve will get divided into a number of pieces given by the Segments input.

## Outputs

Section anchor. ^rst-ba81175fea78d2ac

**Mesh**
Standard geometry output.

**Vertex Face**
A boolean field indicating the "vertex mesh faces".
These are the new faces that form around a bevel-invovled vertex,
both for edge beveling and vertex beveling.

**Edge Face**
A boolean field indicating the "edge mesh faces".
These are the new faces that go along the length of beveled edges, when edge beveling.
There are no edge mesh faces when vertex beveling.

**Outer Edge**
A boolean field indicating the new edges that are on the outside of the faces making
up a beveled edge.
If there is only 1 segment then these will just be the two edges of the beveled face quad
that go along the original faces.
If there is more than 1 segment then the inner edges between those two outer edges are skipped.

**Mid Edge**
A boolean field indicating the edge that goes down the middle of the "edge mesh faces".
There is only a Mid Edge if there are 2 or more segments.
If the number of segments is odd then there isn't an exact middle, so the mid edge is rounded
down from the middle.

## Examples

Section anchor. ^rst-88553fca8f8aa5a3

A number of controls are available in the bevel modifier but not in the bevel node.
Most of these controls can be achieved by adding nodes in front of the inputs or after the outputs.

For example, to apply the *Angle Limit Method* control, we can make use of an *Edge Angle* node
to measure the angle between the two faces attached to a manifold edge, and then compare that
to a desired threshold and use the result of that comparison to select the edges to bevel.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeMeshBevel_example.webp).
> Figure option: :align: center
> Figure option: :alt: Angle Limit example.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/mesh_bevel.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/operations/mesh_bevel.html)
