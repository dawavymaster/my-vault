---
title: "Median Point"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/controls/pivot_point/median_point.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/pivot_point/median_point.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/pivot_point/median_point.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Median Point

Section anchor. ^rst-ba2f2c7413599569

**UI reference**
:Mode:      Object Mode and Edit Mode
:Location:  **Header → Transform Pivot Point → Median Point** ([icon omitted: pivot_median])
:Shortcut:  **Period**
Places the pivot point at the averaged-out position of the selected items.

## In Object Mode

Section anchor. ^rst-478eb3f845dd5576

In Object Mode, the Median Point is the averaged-out position of the
[origins](../../../../scene_layout/object/origin.md) of the selected objects.
The shape and size of the objects is not taken into account.

Origins can be chosen freely and can even lie outside their object's
geometry, so that the Median Point is not always what you might expect.

Reference anchor: `fig-view3d-median-point-object-mode`. ^rst-ff5c43fcbf733a96

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_pivot-point_median-point_object-mode.png).
> Figure option: :align: center
Median points in Object Mode.

## In Edit Mode

Section anchor. ^rst-4391c0bf82b0084a

In Edit Mode, the Median Point is the averaged-out position of the
selected vertices. This means that the pivot point will shift towards
the area with the densest geometry.

In the example below, the pivot point lies perfectly in the middle
if both cubes have the same number of vertices, but heavily leans towards
the side if one cube is subdivided -- even though both cubes still
have the same size.

Reference anchor: `fig-view3d-median-point-edit-mode`. ^rst-910557ef56251c4d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_pivot-point_median-point_edit-mode.png).
> Figure option: :align: center
Median points in Edit Mode.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/pivot_point/median_point.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/controls/pivot_point/median_point.html)
