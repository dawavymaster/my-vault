---
title: "Flip Faces Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/operations/flip_faces.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/flip_faces.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/flip_faces.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Flip Faces
Reference anchor: `bpy.types.GeometryNodeFlipFaces`. ^rst-4f62e0bb354e650c

# Flip Faces Node

Section anchor. ^rst-8bd7ad942fff3561

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeFlipFaces.webp).
> Figure option: :align: right
> Figure option: :alt: Flip Faces node.
The *Flip Faces Node* reverses the order of the vertices and edges of each selected face.
The most common use of this node is to flip the normals of a face.
Any [face corner domain](../../attributes_reference.md#^rst-61216617675fb2cb) attributes of selected faces are also reversed.

Though this node is usually used to affect normals, it is not called "Flip Normals" for an important reason.
The node does not actually interact with normals directly. Normals are defined by the
[right hand rule ](https://en.wikipedia.org/wiki/Right-hand_rule#Curve_orientation_and_normal_vectors),
so if a face's vertex list is reversed, then its normal will point in the opposite direction.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Mesh**
Standard geometry input.

**Selection**
Whether to flip the direction of each face.
True values mean the face will be flipped, false means the face will be unaffected.

## Output

Section anchor. ^rst-0c5f97224d884fa8

**Mesh**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/operations/flip_faces.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/operations/flip_faces.html)
