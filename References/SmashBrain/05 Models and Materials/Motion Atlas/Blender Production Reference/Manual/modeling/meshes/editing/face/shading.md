---
title: "Shade Smooth & Flat"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/face/shading.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/shading.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/shading.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Shade Smooth & Flat

Section anchor. ^rst-365fd4cb91a40f0f

Reference anchor: `bpy.ops.mesh.faces_shade_smooth`. ^rst-775993929d47486f

## Shade Smooth

Section anchor. ^rst-6003098fd23c61e0

**UI reference**
:Mode:      Edit Mode
:Menu:      **Face → Shade Smooth**
Marks the selected faces for smooth shading so that the boundaries between them become blurred
and hard to see. This is useful for rounded and organic surfaces.

More specifically, this makes the face corner normals at each vertex all point in the same direction
(namely the average of the face normals).

**Tip**
After using *Shade Smooth* on a mesh and blurring all its edges, you can use
[Mark Sharp](../edge/edge_data.md#^rst-c489de310315e868) to selectively make some edges sharp again.

Alternatively, use [bpy.ops.object.shade_auto_smooth](../../../../scene_layout/object/editing/shading.md#^rst-82ff2780319b5ab1) to automatically apply smooth
shading to flattish areas while keeping corners sharp.

Reference anchor: `bpy.ops.mesh.faces_shade_flat`. ^rst-de2d5afa1ee20c74

## Shade Flat

Section anchor. ^rst-ed21ae5d1f77df45

**UI reference**
:Mode:      Edit Mode
:Menu:      **Face → Shade Flat**
Marks the selected faces for flat shading so that the boundaries between them become sharp and
clearly visible. This is useful for machines, crystals, etc.

More specifically, this makes each face corner normal match the corresponding face normal.

**See also**
[Shading](../../../../scene_layout/object/editing/shading.md)

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/shading.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/face/shading.html)
