---
title: "Selecting Point Cloud Objects"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/point_cloud/selecting.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/point_cloud/selecting.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/point_cloud/selecting.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Selecting Point Cloud Objects

Section anchor. ^rst-760a2ae20b222d0f

This section describes the available selection operators when working with point cloud objects in *Edit Mode*.
These operators allow you to quickly select or deselect points for further editing or transformation.

Reference anchor: `bpy.ops.pointcloud.select_all`. ^rst-51dcd9f2622d8610

## All

Section anchor. ^rst-a811a4d3f5cf51e3

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → All**
:Shortcut:  **A**
Selects all points in the point cloud.

## Select None

Section anchor. ^rst-3a407506098c82c6

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → None**
:Shortcut:  **Alt-A**
Deselects all currently selected points in the point cloud.

## Select Invert

Section anchor. ^rst-714d5baf5462f355

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Invert**
:Shortcut:  **Ctrl-I**
Inverts the selection state of each point in the point cloud:

- Points that were selected become deselected.
- Points that were not selected become selected.

This operator is useful for quickly selecting the opposite subset of points in your current selection.

Reference anchor: `bpy.ops.pointcloud.select_random`. ^rst-bc13714eb4bfc7a3

## Select Random

Section anchor. ^rst-b861fe4059a01aba

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Random**
Selects a random subset of points in the point cloud.

**Seed**
The [Seed](../../glossary/index.md#^rst-02891a3c4b9eeaf5) value used by the pseudo-random number generator.
Adjusting this value changes which points are randomly selected.
**Probability**
A value between 0.0 and 1.0 that determines the percentage of points to be selected.
For example, a value of 0.25 selects roughly 25% of the points.

This operator is useful for procedural modeling, scattering, or testing effects with a random distribution.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/point_cloud/selecting.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/point_cloud/selecting.html)
