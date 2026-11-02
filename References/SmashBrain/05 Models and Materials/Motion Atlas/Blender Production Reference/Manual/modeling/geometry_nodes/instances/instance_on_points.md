---
title: "Instance on Points Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/instances/instance_on_points.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/instance_on_points.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/instance_on_points.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Instance on Points
Reference anchor: `bpy.types.GeometryNodeInstanceOnPoints`. ^rst-b8c08331f125f6ec

# Instance on Points Node

Section anchor. ^rst-ee48f9ceee89cd1b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeInstanceOnPoints.webp).
> Figure option: :align: center
> Figure option: :alt: Instance on Points node.
The *Instance on Points* node adds a reference to a geometry to each of the points present
in the input geometry. Instances are a fast way to add the same geometry to a scene many times
without duplicating the underlying data. The node works on any geometry type
with a *Point* domain, including meshes, point clouds, and curve control points.

Any attributes on the points from the *Geometry* input will be available on the instance
domain of the generated instances.

**Tip**
The [bpy.ops.object.duplicates_make_real](../../../scene_layout/object/editing/apply.md#^rst-55e536f5631b870a) operator can be used to create objects
from instances generated with this node.

**Note**
To instance object types that do not contain geometry, like a light object, the
[Object Info Node](../input/scene/object_info.md) can be used. Other objects like
[Metaball](../../metas/introduction.md) objects are not supported for instancing.

## Inputs

Section anchor. ^rst-033d7eab8909de58

**Points**
Standard geometry input. The position of the points of this geometry affect the transforms of
each instance output.

**Note**
If the input geometry contains instances, the node will create more instances on
the points inside the instances, creating [nested instancing](../instances.md#^rst-a31d70c082d89af0).
In this case, each new instance will have the transform created by the node from the *Rotation*
and *Scale* inputs, but it will *also* be transformed based on the parent instances.

**Selection**
Whether to instance on each point. True values mean an instance will be generated on the point,
false values mean the point will be skipped.

**Instance**
The geometry to instance on each selected point. This can contain real geometry, or multiple instances,
which can be useful when combined with the *Pick Instance* option.

**Pick Instances**
If enabled, instead of adding the entire geometry from the *Instance* input on every point,
choose an instance from the instance list of the geometry based on the *Instance Index* input.
This option is intended to be used with the [Collection Info Node](../input/scene/collection_info.md).

**Instance Index**
The selection of index for every selected point, only used when *Pick Instances* is true.
By default the point [ID](../geometry/read/id.md) is used,
or the [index](../geometry/read/input_index.md) if that doesn't exist.
Negative values or values that are too large are wrapped around to the other end of
the instance list.

**Rotation**
The [Euler](../../../glossary/index.md#^rst-494d7d2b51944dab) rotation for every instance. This can use the rotation output of nodes like
[Distribute Points on Faces](../point/distribute_points_on_faces.md)
and [Curve to Points](../curve/operations/curve_to_points.md). An Euler rotation
can also be created from a direction vector like the [normal](../geometry/read/normal.md)
with the [Align Rotation to Vector Node](../utilities/rotation/align_rotation_to_vector.md).

**Scale**
The size of each generated instance.

## Outputs

Section anchor. ^rst-3b5f9b48b89df7c5

**Instances**
Standard geometry output. If the `id` attribute exists on the input geometry,
it will be copied to the result instances.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/instance_on_points.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/instances/instance_on_points.html)
