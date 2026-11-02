---
title: "Set Material Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/material/set_material.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/material/set_material.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/material/set_material.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set Material
Reference anchor: `bpy.types.GeometryNodeSetMaterial`. ^rst-7d1f9436bd841395

# Set Material Node

Section anchor. ^rst-71eaaf0b9d212d0f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSetMaterial.webp).
> Figure option: :align: right
> Figure option: :alt: Set Material node.
The *Set Material* changes the material assignment in the specified selection,
by adjusting the `material_index` attribute. If the material is already used
on the geometry, the existing material index will be reused.

**Note**
This node adjusts mesh, curves, point clouds, and volume data;
other data types do not support materials.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Geometry**
Standard geometry input containing a mesh.

**Material**
The material to apply to the geometry.

**Selection**
Whether to change the material of each face.
True values mean the material will be changed, false values mean it will remain the same.

Note, volumes and point clouds only support a single material,
in these cases a field input will be ignored.

## Outputs

Section anchor. ^rst-0a9edfd3162e9a80

**Geometry**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/material/set_material.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/material/set_material.html)
