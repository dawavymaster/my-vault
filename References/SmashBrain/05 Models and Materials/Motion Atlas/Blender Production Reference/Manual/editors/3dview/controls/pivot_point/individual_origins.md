---
title: "Individual Origins"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/controls/pivot_point/individual_origins.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/pivot_point/individual_origins.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/pivot_point/individual_origins.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Individual Origins

Section anchor. ^rst-f3dca832b2dea828

**UI reference**
:Mode:      Object Mode and Edit Mode
:Location:  **Header → Transform Pivot Point → Individual Origins** ([icon omitted: pivot_individual])
:Shortcut:  **Period**
While the other pivot point modes transform the whole selection around one point,
Individual Origins transforms each item around itself.

## In Object Mode

Section anchor. ^rst-478eb3f845dd5576

Each object gets transformed around its [origin](../../../../scene_layout/object/origin.md),
which is a point that can be chosen freely and doesn't have to be in the center.
In the example below, the orange rectangle has it in a corner instead.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_pivot-point_individual-origins_rotation-around-center.png).
> Figure option: :align: center
Rotation around individual origins.

The images below compare Individual Origins to [Median Point](median_point.md).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_pivot-point_individual-origins_objects-rotate.png).
> Figure option: :align: center
Starting situation, rotation around Individual Origins, rotation around Median Point.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_pivot-point_individual-origins_objects-scale.png).
> Figure option: :align: center
Starting situation, scaling using Individual Origins, scaling using Median Point.

## In Edit Mode

Section anchor. ^rst-2525df84d8711966

Each selected element is transformed around its own centerpoint.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_pivot-point_individual-origins_rotation-faces.png).
> Figure option: :align: center
Starting situation, rotation around Individual Origins, rotation around Median Point.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_controls_pivot-point_individual-origins_scale-individual-faces.png).
> Figure option: :align: center
Starting situation, scaling using Individual Origins, scaling using Median Point.

When you transform adjacent faces or edges, they are treated as a single element
(meaning they don't become disconnected).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/controls/pivot_point/individual_origins.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/controls/pivot_point/individual_origins.html)
