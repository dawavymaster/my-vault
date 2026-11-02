---
title: "Instance on Elements Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/instances/instance_on_elements.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/instance_on_elements.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/instance_on_elements.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Instance on Elements
# Instance on Elements Node

Section anchor. ^rst-d4e66dd5c1081da3

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeInstanceOnElements.webp).
> Figure option: :align: right
> Figure option: :alt: Instance on Elements node.
The *Instance on Elements* node creates instances of an object, collection, or geometry
on selected elements of an input geometry.
It can be used to distribute instances on points, edges, faces, or face corners,
providing flexibility for procedural instancing workflows.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Geometry**
The geometry on which to create instances.

**Instance On**
The geometry element type to instance on.

- :Points: Instances are created at the location of each point.
- :Edges: Instances are placed along edges.
- :Faces: Instances are placed on the surface of each face.
- :Corners: Instances are created at each face corner (vertex per face).

**Mask**
A selection controlling which elements are used for instancing.
Floating-point values between 0 and 1 are treated as probabilistic selections,
resulting in a random subset of elements being used.

**Input Type**
Defines how the instance geometry input is provided.

- :Data-Block: Instances are created from an object or collection data-block.
- :Geometry: Instances are created from input geometry provided to the node.

**Instance Type **Data-Block****
When using *Data-Block* input, determines whether to instance an *Object* or a *Collection*.

**Object / Collection **Data-Block****
The specific object or collection to instance when using *Data-Block* input mode.

**Instance **Geometry****
The geometry to instance when using *Geometry* input mode.

**Realize Instances**
Converts all instances into real geometry, producing a single combined geometry output.
This can be required for some subsequent geometry operations or modifiers.

**Keep Surface**
Keeps the underlying surface used for instancing, rather than outputting only the instances.

**Seed**
Random seed value used to vary random selections or random instance indexing.

### Pick Instance **Data-Block** **Collection**

Section anchor. ^rst-dd7d529944753ff6

When instancing from a collection, this option enables random or controlled selection
of which child object to instance per element.

**Instance Index**
Determines how a child instance is chosen from the collection.

**:Random:**
Picks a random object from the collection for each element.
**:Sequence:**
Cycles through objects in collection order.
**:Input:**
Uses the value from the *Instance Index* input socket.

**Instance Index **Input****
Specifies the index of the object in the collection to be instanced,
used when the *Instance Index* method is set to *Input*.

### Transform

Section anchor. ^rst-792d0ddc755fd42e

**Surface Offset**
Moves instances along the element normal, offsetting them from the surface.

**Align Rotation**
Aligns instance rotation to the orientation of the geometry element (e.g., normal direction).

**Scale**
Controls the uniform or per-axis scaling of instances.

## Outputs

Section anchor. ^rst-e334032ccb55a971

**Geometry**
The resulting geometry containing all instances created on the selected elements.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/instance_on_elements.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/instances/instance_on_elements.html)
