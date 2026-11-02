---
title: "Smooth By Angle Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/normals/smooth_by_angle.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/normals/smooth_by_angle.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/normals/smooth_by_angle.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Smooth By Angle Modifier
# Smooth By Angle Modifier

Section anchor. ^rst-2d2cb4ccdc44742d

Sets the sharpness of mesh edges based on the angle between the neighboring faces.

**Note**
This is a geometry nodes asset that is included in the bundled ["Essentials" asset library](../../../files/asset_libraries/introduction.md#^rst-f8cffa66008b3464).

**Tip**
This modifier can easily be added to an object with [bpy.ops.object.shade_auto_smooth](../../../scene_layout/object/editing/shading.md#^rst-82ff2780319b5ab1)
or removed with [bpy.ops.object.shade_smooth](../../../scene_layout/object/editing/shading.md#^rst-00db34d9826fe1c6) or [bpy.ops.object.shade_flat](../../../scene_layout/object/editing/shading.md#^rst-4307767059abc85e).

## Options

Section anchor. ^rst-4d27da80ca83ab36

**Angle**
Maximum angle between face normals that will be considered as smooth.
**Ignore Sharpness**
Smooth all edges, even if they have been marked as [Sharp](../../meshes/editing/edge/edge_data.md#^rst-c489de310315e868).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/normals/smooth_by_angle.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/normals/smooth_by_angle.html)
