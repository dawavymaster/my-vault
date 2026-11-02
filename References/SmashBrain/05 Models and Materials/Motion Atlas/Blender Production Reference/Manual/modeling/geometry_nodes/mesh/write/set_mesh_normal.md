---
title: "Set Mesh Normal Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/mesh/write/set_mesh_normal.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/write/set_mesh_normal.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/write/set_mesh_normal.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set Mesh Normal
Reference anchor: `bpy.types.GeometryNodeSetMeshNormal`. ^rst-5ae41ccb21978276

# Set Mesh Normal Node

Section anchor. ^rst-8bdc1490736e6bb3

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSetMeshNormal.webp).
> Figure option: :align: right
> Figure option: :alt: Set Mesh Normal node.
The *Set Mesh Normal* node stores a normal vector for each mesh element.

This can be used to control shading appearance and influence subsequent operations that rely on surface normals.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Mesh**
Standard geometry input.

**Remove Custom **Sharpness mode****
If enabled, removes any existing custom normals or sharpness data.

**Edge Sharpness **Sharpness mode****
Boolean field that defines whether an edge is marked sharp.
True values result in sharp edges; false values result in smooth shading.

**Face Sharpness **Sharpness mode****
Boolean field that defines whether a face is marked flat.
True values result in flat-shaded faces; false values result in smooth shading.

**Custom Normal **Free mode**, **Tangent Space mode****
The vector to store as the custom normal.

## Properties

Section anchor. ^rst-4f8c51e4ce379cd4

**Mode**
Storage mode for custom normal data:

**:Sharpness:**
Store the sharpness of each face or edge. Similar to the "Shade Smooth" and "Shade Flat" operators.
**:Free:**
Store custom normals as simple vectors in the local space of the mesh.
This is efficient and fast to evaluate but does not support deformation.
**:Tangent Space:**
Store normals in a deformation dependent custom transformation space.
This method is slower, but can be better when subsequent operations
change the mesh without handling normals specifically.

**Domain **Free mode****
[Attribute domain](../../attributes_reference.md#^rst-61216617675fb2cb)  to store free custom normals.

- :Point: Store normals per vertex.
- :Face: Store normals per face.
**:Face Corner:**
Store normals per face corner, this domain is necessary to bake
existing mixed sharp and smooth edges into the custom normal vectors.

## Outputs

Section anchor. ^rst-a76df83f5e9e73f0

**Mesh**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/mesh/write/set_mesh_normal.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/mesh/write/set_mesh_normal.html)
