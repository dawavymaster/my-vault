---
title: "Editing Point Cloud Objects"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/point_cloud/editing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/point_cloud/editing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/point_cloud/editing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Editing Point Cloud Objects

Section anchor. ^rst-11220c0aa6211140

In *Edit Mode*, you can apply basic editing operations to point cloud objects.

**Tip**
Point clouds can be [converted to or from mesh objects](../../scene_layout/object/editing/convert.md)
for workflows that require geometry-based editing or further processing.

## Transform

Section anchor. ^rst-cba22ab889048ad3

**UI reference**
:Mode:      Edit Mode
:Menu:      **Point Cloud → Transform**
Standard transformation operators such as **Move**, **Rotate**, and **Scale**
can be used to manipulate selected points within the point cloud.

These operators are useful for repositioning, aligning, or reshaping clusters of points manually.

Reference anchor: `bpy.ops.pointcloud.duplicate_move`. ^rst-249c13838e0acde3

## Duplicate

Section anchor. ^rst-a254cb22c6653d6c

**UI reference**
:Mode:      Edit Mode
:Menu:      **Point Cloud → Duplicate**
:Shortcut:  **Shift-D**
Creates a copy of the selected points and reposition the duplicated points.

Duplicated points inherit all attributes from the original points.
- Can be used for manually scattering point clusters or duplicating specific regions for further modification.

Reference anchor: `bpy.ops.pointcloud.attribute_set`. ^rst-b6665a1880295289

## Set Attribute

Section anchor. ^rst-d769be70ade4a662

**UI reference**
:Mode:      Edit Mode
:Menu:      **Point Cloud → Set Attribute**
Opens a pop-up window showing the name of the [Active](../../glossary/index.md#^rst-ba5d4c21c3e5957a) [Attribute](../../glossary/index.md#^rst-9f92166dd94831d6)
as well as the value of that attribute for the selected points
From there, you assign a new value to a selected attribute across all selected points.

This tool is useful for uniformly setting attribute values such as size, color, or velocity across selected points.

Reference anchor: `bpy.ops.pointcloud.delete`. ^rst-9d3256e178113fcf

## Delete

Section anchor. ^rst-db34e25ccdb4b087

**UI reference**
:Mode:      Edit Mode
:Menu:      **Point Cloud → Delete**
:Shortcut:  **X** or **Delete**
Removes selected points from the point cloud.

Reference anchor: `bpy.ops.pointcloud.separate`. ^rst-0488beeb2601fa2a

## Separate

Section anchor. ^rst-9d906f8197fb318b

**UI reference**
:Mode:      Edit Mode
:Menu:      **Point Cloud → Separate**
:Shortcut:  **P**
Creates a new point cloud object from the currently selected points.

This is useful for breaking a larger scan or dataset into manageable segments
or organizing different regions of points into separate objects.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/point_cloud/editing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/point_cloud/editing.html)
