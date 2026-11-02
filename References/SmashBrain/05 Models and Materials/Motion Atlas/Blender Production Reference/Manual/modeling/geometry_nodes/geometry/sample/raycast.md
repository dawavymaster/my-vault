---
title: "Raycast Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/sample/raycast.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/sample/raycast.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/sample/raycast.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Raycast
Reference anchor: `bpy.types.GeometryNodeRaycast`. ^rst-12a31fed9fcdf4ef

# Raycast Node

Section anchor. ^rst-014138e4030ef7f7

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeRaycast.webp).
> Figure option: :align: center
> Figure option: :alt: Raycast node.
The *Raycast* node intersects rays from one geometry onto another. The source geometry is defined by
the context of the node that the *Raycast* node is connected to.
Each ray computes hit points on the target mesh and outputs normals, distances
and any surface attribute specified.

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Target Geometry**
Geometry that rays are tested against.

**Attribute**
An optional field input evaluated on the *Target Geometry* that will be interpolated at the hit points.
The resulting values are outputted with the *Attribute* output.

**Interpolation**
How attributes of the target mesh are mapped to the attribute values on the result geometry.

**:Interpolated:**
Vertex and corner attributes are interpolated smoothly, with a barycentric function.
**:Nearest:**
Choose the value of the closest vertex without interpolating.

**Source Position**
The position from where to start each ray. By default, this is the same as
if the [Position Node](../read/position.md) was connected.

**Ray Direction**
Direction of each ray from the starting position.
The field is evaluated on the geometry from the context of the field evaluation, not the *Target Geometry*.

**Ray Length**
Maximum distance a ray can travel before being considered "no hit".

## Properties

Section anchor. ^rst-d1f3ef39ac14d999

**Data Type**
The [data type](../../attributes_reference.md#^rst-633b14f2afe27db7) used for the evaluated data.

## Outputs

Section anchor. ^rst-b3ebc2cd1c4bb34a

**Is Hit**
Boolean output that is true for each ray which has hit the *Target Geometry*.

**Hit Position**
The location of the intersection point with the target mesh.

**Hit Normal**
The surface [Normal](../../../../glossary/index.md#^rst-26d54bb961ac832a) vector at the hit location.

**Hit Distance**
The distance from the *Source Position* to the *Hit Position*.
If the ray does not hit, the *Ray Length* is returned.

**Attribute**
Interpolated values of the *Attribute* input sampled at the *Hit Position*.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/sample/raycast.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/sample/raycast.html)
