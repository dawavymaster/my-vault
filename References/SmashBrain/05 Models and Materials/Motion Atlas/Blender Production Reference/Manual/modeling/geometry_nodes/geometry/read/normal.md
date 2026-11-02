---
title: "Normal Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/read/normal.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/read/normal.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/read/normal.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Normal
Reference anchor: `bpy.types.GeometryNodeInputNormal`. ^rst-3a9ac97aedf7e4f7

# Normal Node

Section anchor. ^rst-47dacdcc7e32abd9

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeInputNormal.webp).
> Figure option: :align: right
> Figure option: :alt: Normal node.
The *Normal* node returns a vector for each evaluated point indicating the
[normal direction](../../../meshes/structure.md#^rst-fb1b94549a36d557). The output can depend
on the attribute domain used in the node evaluating the field, but the output
is always a normalized [unit vector ](https://en.wikipedia.org/wiki/Unit_vector).

**:Face:**
On the face domain, the normal is the "up" direction of the face.

**:Mesh Vertices:**
For mesh vertices, the normal is an average of the surrounding face normals.
If the vertex does not have any connected faces, the output is simply the normalized position
of that vertex.

**:Edge:**
The normal output for each edge is the average of the edge's two vertex normals.

**:Face Corner:**
The output for each face corner is the same as the face normal of the corresponding face.

**:Curve Control Points:**
The output of this node when used for curve geometry is the evaluated normal of the curve,
which depends on the twist method. The normal vector is always perpendicular to the direction
of the curve's path at every point.

**Warning**
For NURBS and Bézier spline curves, keep in mind that the value retrieved from this node is
the value at every control point, which may not correspond to the visible *evaluated* points.
For NURBS splines the difference may be even more pronounced and the result may not be as expected.
A [Resample Curve Node](../../curve/operations/resample_curve.md) can be used to create a poly spline,
where there is a control point for every evaluated point.

## Inputs

Section anchor. ^rst-593d321b3851e301

This node has no inputs.

## Outputs

Section anchor. ^rst-2a97b16e1a7dd610

**Normal**
Vector indicating the normal of each geometry element.

**True Normal**
For meshes, outputs normals without [custom normals](../../../meshes/structure.md#^rst-16b24155fe7ed35b) attributes taken into
account.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/read/normal.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/read/normal.html)
