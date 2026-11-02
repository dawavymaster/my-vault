---
title: "Bounding Box Center"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/controls/pivot_point/bounding_box_center.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/pivot_point/bounding_box_center.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/pivot_point/bounding_box_center.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Bounding Box Center

Section anchor. ^rst-21f48e102f895b0d

**UI reference**
:Mode:      Object Mode and Edit Mode
:Location:  **Header → Transform Pivot Point → Bounding Box Center** ([icon omitted: pivot_boundbox])
:Shortcut:  **Period**
In this mode, the pivot point lies at the center of the bounding box, which is a box that's
wrapped as tightly as possible around the selection while still being aligned to the world axes.

## In Object Mode

Section anchor. ^rst-8df35290f260cbfc

The pivot point becomes the center of the bounding box *around the selected objects'
origin points*, not their geometry.

This means that, if you have a single object selected, the pivot point is the same
as the object's [origin point](../../../../scene_layout/object/origin.md) -- which can be customized
and doesn't have to be in the center. In the example below, the orange rectangle
has it in a corner instead.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_pivot-point_bounding-box-center_object-mode_single.png).
> Figure option: :align: center
Single object rotation.

If you have multiple objects selected, the pivot point becomes the center
of an imaginary box around their origins.

The image below shows the difference between Bounding Box Center
and [Median Point](median_point.md).
The latter calculates the average position of the origins,
meaning that the pivot point shifts towards the area with the most objects.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_pivot-point_bounding-box-center_object-mode_multiple.png).
> Figure option: :align: center
Difference between "Bounding Box Center" (left) and "Median Point" (right).

## In Edit Mode

Section anchor. ^rst-a4244f1406653533

The pivot point becomes the center of the bounding box around the selected mesh elements.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_pivot-point_bounding-box-center_edit-mode-rotation.png).
> Figure option: :align: center
The effects of rotation in different mesh selection modes.
The pivot point is shown by a yellow circle.

Median Point may again give a different result.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_pivot-point_bounding-box-center_median-point.png).
> Figure option: :align: center
Difference between "Bounding Box Center" (left) and "Median Point" (right).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/pivot_point/bounding_box_center.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/controls/pivot_point/bounding_box_center.html)
