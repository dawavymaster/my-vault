---
title: "Geometry Data"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/properties/custom_data.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/properties/custom_data.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/properties/custom_data.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Geometry Data

Section anchor. ^rst-681a7ccabf053fd9

This panel is used to manage any generic data attributes that a mesh could have.

**Warning**
Clearing any data will result in the data loss of these values.

Reference anchor: `bpy.ops.mesh.customdata_mask_clear`. ^rst-cc0a0f3b6b610694

**Clear Sculpt Mask Data**
Deletes the internal `sculpt_mask` attribute.
This attribute is used by the [Sculpt Masking Feature](../../../sculpt_paint/sculpting/introduction/visibility_masking_face_sets.md#^rst-9ec2eac94502c687).

Reference anchor: `bpy.ops.mesh.customdata_face_sets_clear`. ^rst-cc0258139ddb72f9

**Clear Sculpt Face Sets**
Deletes the internal `sculpt_face_set` attribute.
This attribute is used by the [Sculpt Face Set Feature](../../../sculpt_paint/sculpting/introduction/visibility_masking_face_sets.md#^rst-d683156ac3ce4984).

Reference anchor: `bpy.ops.mesh.customdata_skin_clear`. ^rst-7b0ed6a87ed7b155

Reference anchor: `bpy.ops.mesh.customdata_skin_add`. ^rst-79e66491446724cb

**Add/Clear Skin Data**
Used to manage the skin data which is used by the [Skin Modifier](../../modifiers/generate/skin.md).
This operator can be needed in case a Skin modifier is created but no skin data exist.

Reference anchor: `bpy.ops.mesh.reorder_vertices_spatial`. ^rst-0c7b0823106e51bc

**Reorder Mesh Spatially**
The operation sorts the vertex and face indices according to their location in space,
so nearby geometry elements are also nearby in memory.

This does not change the visible geometry or topology of the mesh.
This does however improve performance in areas where spatial coherence is important, such as:

  - Faster BVH (Bounding Volume Hierarchy) building for rendering and viewport performance.
  - Improved memory access patterns during sculpting on high-poly meshes.
  - Potentially smoother interaction in edit and sculpt modes on dense geometry.

**Warning**
- Vertex and face indices will change.
This can break any workflows that rely on stable indices, such as shape keys, UV maps,
or external scripts referencing vertex indices.
- Use with caution on meshes that are already bound to rigs or shape keys.

**Tip**
This operator is most useful for static high-resolution meshes used in sculpting or rendering,
where index stability is less important than performance.

For meshes used in animation or deformation, it is generally safer to avoid reordering.

Reference anchor: `bpy.ops.mesh.customdata_custom_splitnormals_clear`. ^rst-3aecffa0356db87d

Reference anchor: `bpy.ops.mesh.customdata_custom_splitnormals_add`. ^rst-130ee2a1bb8478b6

**Add/Clear Custom Split Normals Data**
Adds [Custom Split Normals](../structure.md#^rst-16b24155fe7ed35b) data, if none exists yet.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/properties/custom_data.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/properties/custom_data.html)
