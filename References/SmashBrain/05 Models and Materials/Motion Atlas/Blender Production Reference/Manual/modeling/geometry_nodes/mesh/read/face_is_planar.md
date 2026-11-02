---
title: "Is Face Planar Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/read/face_is_planar.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/face_is_planar.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/face_is_planar.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Is Face Planar
Reference anchor: `bpy.types.GeometryNodeInputMeshFaceIsPlanar`. ^rst-255cdd29b3ffcacf

# Is Face Planar Node

Section anchor. ^rst-9e5c95b7791c6667

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeInputMeshFaceIsPlanar.webp).
> Figure option: :align: right
> Figure option: :alt: Is Face Planar Node.
The *Is Face Planar* node outputs whether every triangle of a
[quads](../../../../glossary/index.md#^rst-37c7933af22f0949) or [N-gons](../../../../glossary/index.md#^rst-c760deee63cd5803) is on the same plane as all of the others, in
other words, if they have the same [normal](../../../meshes/editing/mesh/normals.md).

For example, a non-planar face can be created by moving a single vertex in a face but not
the others. Triangles will always be planar.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Threshold**
The distance a point can be from the surface before the face is no longer
considered planar.

## Outputs

Section anchor. ^rst-0bd61353978ea2af

**Planar**
Whether each mesh face is planar.

## Examples

Section anchor. ^rst-632eb4506c5504be

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_input_face-is-planar_simple.png).
> Figure option: :align: center
Combined with the [Set Material Node](../../geometry/material/set_material.md),
this node is used to visualize all non-planar faces in a mesh.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/face_is_planar.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/read/face_is_planar.html)
