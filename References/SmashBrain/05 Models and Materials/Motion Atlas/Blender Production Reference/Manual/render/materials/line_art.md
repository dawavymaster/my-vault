---
title: "Line Art"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/materials/line_art.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/line_art.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/line_art.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.MaterialLineArt`. ^rst-3a103b82f7e2e50e

# Line Art

Section anchor. ^rst-afa28b0a8406ce95

**UI reference**
:Panel:     **Material → Line Art**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_materials_line-art_panel.png).
> Figure option: :align: right
Line Art material properties.

Reference anchor: `bpy.types.MaterialLineArt.use_material_mask`. ^rst-e642abee9abd461b

**Material Mask**
Material masks are a way to provide Line Art extra information about faces that caused the occlusion.
So edges occluded by those faces can be selected to have different styles.

Reference anchor: `bpy.types.MaterialLineArt.use_material_mask_bits`. ^rst-1c3e4c1bcf255214

**Masks**
The layer to include faces of the current material.

Reference anchor: `bpy.types.MaterialLineArt.mat_occlusion`. ^rst-51f7f93a34cf8211

**Levels**
Faces with this material will behave as if it has set number of layers in occlusion.

Reference anchor: `bpy.types.MaterialLineArt.use_intersection_priority_override`. ^rst-f8d9defa60636614

Reference anchor: `bpy.types.MaterialLineArt.intersection_priority`. ^rst-e49dbef9160d1b59

**Intersection Priority**
Assigns an intersection priority value for this material.
Note that this priority takes precedent over [Object](../../scene_layout/object/properties/line_art.md#^rst-46bbe937e499ab47)
or [Collection](../../scene_layout/collections/collections.md#^rst-f9b0e35a42106d18) priority values.
The intersection line will be included into the object with the higher intersection priority value.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/materials/line_art.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/materials/line_art.html)
