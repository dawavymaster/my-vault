---
title: "Face Data"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/face/face_data.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/face_data.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/face_data.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Face Data

Section anchor. ^rst-6c376bddfd0c1686

Reference anchor: `bpy.ops.mesh.colors_rotate`. ^rst-4908a5380c24110c

## Rotate Colors

Section anchor. ^rst-0e5c801152742196

**UI reference**
:Mode:      Edit Mode
:Menu:      **Face → Face Data → Rotate Colors**
Rotates the colors for the active
[Color Attribute](../../properties/object_data.md#^rst-904ff75ba84da61f)
inside each selected face either clockwise or counterclockwise.

Reference anchor: `bpy.ops.mesh.colors_reverse`. ^rst-f1ad685bad6b9007

## Reverse Colors

Section anchor. ^rst-e0cd7ab410b239d8

**UI reference**
:Mode:      Edit Mode
:Menu:      **Face → Face Data → Reverse Colors**
Mirrors the colors for the active Color Attribute inside each selected face.

## Rotate UVs

Section anchor. ^rst-64b66b14215f2a05

**UI reference**
:Mode:      Edit Mode
:Menu:      **Face → Face Data → Rotate UVs**
See [bpy.ops.mesh.uvs_rotate](../../uv/editing.md#^rst-a37761aa13868feb).

## Reverse UVs

Section anchor. ^rst-30de037a6b38b0df

**UI reference**
:Mode:      Edit Mode
:Menu:      **Face → Face Data → Reverse UVs**
See [bpy.ops.mesh.uvs_reverse](../../uv/editing.md#^rst-180a23908863a365).

Reference anchor: `bpy.ops.mesh.flip_quad_tessellation`. ^rst-d107308b71ba42d6

## Flip Quad Tessellation

Section anchor. ^rst-511da4627334275d

**UI reference**
:Mode:      Edit Mode
:Menu:      **Face → Face Data → Flip Quad Tessellation**
Internally, every [Quad](../../../../glossary/index.md#^rst-37c7933af22f0949) is [tessellated](../../../../glossary/index.md#^rst-e766e87b24d774b5) into two triangles.
This operator swaps the tessellation direction of the selected quads.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_flip-tessellation_before.png).
**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_flip-tessellation_after.png).
**See also**
[Rotate Edge](../edge/rotate_edge.md)
Reference anchor: `bpy.ops.mesh.mark_freestyle_face`. ^rst-e090bcfe1acff571

## Mark/Clear Freestyle Face

Section anchor. ^rst-73d1a3a507817622

**UI reference**
:Mode:      Edit Mode
:Menu:      **Face → Face Data → Mark/Clear Freestyle Face**
Marks or unmarks the selected faces as requiring special Freestyle behavior.
See [freestyle-face-marks](../../../../render/freestyle/view_layer/line_set.md#^rst-75ffa02076af297f).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/face_data.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/face/face_data.html)
