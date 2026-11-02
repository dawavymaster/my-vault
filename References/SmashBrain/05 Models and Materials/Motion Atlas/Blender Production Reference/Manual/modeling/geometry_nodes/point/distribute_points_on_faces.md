---
title: "Distribute Points on Faces"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/point/distribute_points_on_faces.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/distribute_points_on_faces.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/distribute_points_on_faces.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Distribute Points on Faces
Reference anchor: `bpy.types.GeometryNodeDistributePointsOnFaces`. ^rst-ac834698139b5424

# Distribute Points on Faces

Section anchor. ^rst-c13ccf12d0bda4b3

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeDistributePointsOnFaces.webp).
> Figure option: :align: right
> Figure option: :alt: Distribute Points on Faces node.
The *Distribute Points on Faces* node places points on the surface of the input geometry object.
Point, corner, and polygon attributes of the input geometry are transferred to the generated points.
That includes vertex weights and UV maps.
Additionally, the node has *Normal* and *Rotation* outputs.

The node also generates a stable ID, stored in the built-in `id` attribute, used as
a stable identifier for each point. When the mesh is deformed or the density changes
the values will be consistent for each remaining point. This attribute is used in
the [Random Value](../utilities/random_value.md) and
[Instance on Points](../instances/instance_on_points.md) nodes.

## Inputs

Section anchor. ^rst-da0f922a9edd5595

**Mesh**
Standard geometry input.

**Note**
The input geometry must contain a mesh with faces.

**Selection**
The selection of which face corners should be considered for point distribution.

**Distance Min**
The minimal distance points can have to each other.
This option is only available for the *Poisson Disk* distribution method.
At its default value of zero, the node's behavior is the same as it is in *Random* mode,
because none of the internally generated points are removed.

**Density Max**
The point density for the point distribution. The unit is in number of points per square meter.
This value is multiplied by the values from the *Density* input. Only available in *Poisson Disk* mode.

**Note**
This will be capped on distributions by the *Distance Min* option.
If the density is greater than what the minimal distance allows,
no new points will be added after this threshold has been passed.

**Density**
The number of points to distribute per square meter on each mesh face.
This value is multiplied by the values from the *Density Attribute*.

In *Poisson Disk* mode, this value is multiplied by the *Density Max* input for the final density.

**Seed**
The random [Seed](../../../glossary/index.md#^rst-02891a3c4b9eeaf5) to use when generating points.

## Properties

Section anchor. ^rst-b6961a174de928a6

**Distribution Method**
**:Random:**
Distribute points randomly on the surface. This is the fastest distribution method.
**:Poisson Disk:**
Distribute points randomly on the surface while taking a minimum distance into account.

**Legacy Normal**
By default, the node uses smooth and custom normals for the *Normal* and *Rotation* values .
An earlier version of this node only uses "true" normals,
this option brings back this behavior of only using "true" normals.

This option can only be available in the Sidebar.

## Outputs

Section anchor. ^rst-46098b48d2a27b95

**Points**
Generated points. Named attributes are copied to the result mesh, along with the data in the other
attribute field outputs.

**Normal**
The [Normal](../../../glossary/index.md#^rst-26d54bb961ac832a) of the triangle on which each point is scattered.

**Rotation**
An XYZ [Euler](../../../glossary/index.md#^rst-494d7d2b51944dab) rotation built from the normal attribute for convenience. Such a value can also be
built from the normal with the [Euler to Rotation Node](../utilities/rotation/euler_to_rotation.md).
Keep in mind that the Z axis of the result rotation will be arbitrary, since the mesh normal used
to create the rotation does not have enough information to set all three rotation axes.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/point/distribute_points_on_faces.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/point/distribute_points_on_faces.html)
