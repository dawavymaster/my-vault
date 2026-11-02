---
title: "Join Geometry Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/join_geometry.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/join_geometry.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/join_geometry.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Join Geometry
Reference anchor: `bpy.types.GeometryNodeJoinGeometry`. ^rst-ed6b818b6855aa32

# Join Geometry Node

Section anchor. ^rst-4123d9fcb8bc9d68

The *Join Geometry* node merges separately generated geometries into a single one.
If the geometry inputs contain different types of data, the output will also contain different data types.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeJoinGeometry.webp).
> Figure option: :alt: Join Geometry node.
**Note**
The node cannot handle the case when more than one geometry input has a volume component.

## Materials

Section anchor. ^rst-a89d30782678800a

When multiple mesh inputs contain different materials, the material slots from each mesh geometry
are merged so that the output mesh will contain all the input materials.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/join_geometry.rst#L26).

## Attributes

Section anchor. ^rst-ebf6f8d5e19a605e

When merging attributes from multiple geometry inputs, the highest complexity data type is chosen
for the output attribute. For example, if a `weight` attribute is a Boolean on one geometry input
and a vector on another, the `weight` attribute on the output geometry will use the vector data type.

**Note**
Vertex groups are preserved when realizing instances or joining geometries.
If the domain and type propagation rules above result with the vertex domain and float type,
then an attribute will be a vertex group on the output mesh.

In the case where some geometry inputs contain an attribute that the other geometry inputs don't,
that attribute is [default-intialized](../attributes_reference.md#^rst-be90f977e4228701) on all elements of
the geometry inputs that don't have that attribute.
This applies whether that attribute is named or anonymous.

## Indices

Section anchor. ^rst-afe787bc01c2ad3a

When merging multiple geometry inputs, the indices of the elements of each geometry input are not
reordered when merging.

The indices of the elements of the geometry inputs are merged in the order of the geometry inputs
of the multi-input socket. For example, if there are 3 geometry inputs going into the multi-input
socket with indices ranging from 0-9 each, then after merging, the indices of the top geometry
input range from 0-9, the indices of the middle geometry input range from 10-19 and the indices of
the bottom geometry input range from 20-29. As the indices of the elements of the geometry inputs
are not reordered when merging, the indices of the top geometry input are the same as before merging
while the the indices of the middle and bottom geometry input simply have offsets added to their
indices when compared to before merging.

The same behavior applies to material indices.

### Indices of Instanced Geometries

Section anchor. ^rst-0554df8cef57b3e1

When merging multiple geometry inputs that contain instances of geometries, The indices of the instanced
geometries may be reordered when merging. This means that while the order of the indices of the instances
are guaranteed to be the same as before merging, the order of the indices of the geometries that are
being instanced may be different than before merging.

The same behavior applies to material indices.

## Inputs

Section anchor. ^rst-1851392e4fb14936

**Geometry**
Geometry that will be joined. Multiple inputs are allowed.
When the node is muted, only the first link will be passed through.

## Output

Section anchor. ^rst-b192d5b2db1e9ada

**Geometry**
Standard geometry output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/join_geometry.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/join_geometry.html)
