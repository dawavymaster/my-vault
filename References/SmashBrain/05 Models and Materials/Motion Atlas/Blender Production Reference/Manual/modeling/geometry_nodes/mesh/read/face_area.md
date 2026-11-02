---
title: "Face Area Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/read/face_area.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/face_area.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/face_area.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Face Area
Reference anchor: `bpy.types.GeometryNodeInputMeshFaceArea`. ^rst-0d729f511307c8af

# Face Area Node

Section anchor. ^rst-4b73eed615450efa

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeInputMeshFaceArea.webp).
> Figure option: :align: right
> Figure option: :alt: Face Area Node.
The *Face Area* node outputs the surface area of a mesh's faces.
The units are in Blender units no matter the unit system,
equivalent to meters-squared at the default unit scale.

**Note**
For [quads](../../../../glossary/index.md#^rst-37c7933af22f0949) and [N-gons](../../../../glossary/index.md#^rst-c760deee63cd5803), when the face's vertices are not planar,
the output is not necessarily the same as the sum of every one of the face's triangles visible
in the viewport. In this case it should only be used an approximation. In some cases,
the [Triangulate Node](../operations/triangulate.md) can be used to get an exact value.

## Inputs

Section anchor. ^rst-da0f922a9edd5595

This node has no inputs.

## Outputs

Section anchor. ^rst-ca25c01d63546b2d

**Area**
The surface area of each of the mesh's faces.

## Examples

Section anchor. ^rst-d06efdbf7c21a7ad

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_input_face-area_surface-area.png).
> Figure option: :align: right
Combined with the [Attribute Statistic Node](../../attribute/attribute_statistic.md),
this node can be used to calculate the total surface area of a mesh.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/read/face_area.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/read/face_area.html)
