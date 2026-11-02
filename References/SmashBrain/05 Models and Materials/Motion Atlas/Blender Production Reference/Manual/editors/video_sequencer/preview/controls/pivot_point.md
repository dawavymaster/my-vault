---
title: "Pivot Point"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/video_sequencer/preview/controls/pivot_point.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/preview/controls/pivot_point.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/preview/controls/pivot_point.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.SequencerToolSettings.pivot_point`. ^rst-11ea87b871c13317

# Pivot Point

Section anchor. ^rst-aadf1d2c2db2f429

**UI reference**
:Location:  **Header → Pivot Point**
:Shortcut:  **Period**
The Pivot Point is the point around which images are rotated and scaled.
It's indicated by the position of the selected tool's gizmo.

**See also**
The [Transform Pivot Point](../../../3dview/controls/pivot_point/index.md) of the 3D Viewport

**Bounding Box Center ([icon omitted: pivot_boundbox])**
Use the center of the rectangle that's wrapped as tightly as possible around the selected
images' origin points.
**Median Point ([icon omitted: pivot_median])**
Use the averaged-out position of the selected images' origin points.
2D Cursor ([icon omitted: pivot_cursor])
Use the location of the [2D Cursor](../sidebar.md#^rst-d13980a2633b6a33),
for when you want to specify the pivot point by hand.
**Individual Origins ([icon omitted: pivot_individual])**
Rotate/scale each image around its own origin, rather than rotating/scaling
all of them around the same single point like the other options do.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/preview/controls/pivot_point.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/video_sequencer/preview/controls/pivot_point.html)
