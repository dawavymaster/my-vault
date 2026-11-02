---
title: "Sequencer Preview Overlays"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/video_sequencer/preview/display/overlays.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/preview/display/overlays.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/preview/display/overlays.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.SequencerPreviewOverlay`. ^rst-56879ded2d4a9347

# Sequencer Preview Overlays

Section anchor. ^rst-a0075d3df51e6c2e

**UI reference**
:Location:    **Header → Overlays**
Clicking [icon omitted: overlay] (Show Overlays) toggles all overlays in the Video Sequencer.
The drop-down button displays a popover with more detailed settings,
which are described below.

**Image Outline**
Shows an outline around the selected images.

Reference anchor: `bpy.types.SequencerPreviewOverlay.show_cursor`. ^rst-24540ee10b0ab353

2D Cursor
Shows the [editors_sequencer_preview_2d-cursor](../sidebar.md#^rst-d13980a2633b6a33).

**Frame Overlay**
Shows the [Frame Overlay](../sidebar.md#^rst-9cc704775bbf3575)
for comparing the current frame to a reference frame.

Reference anchor: `bpy.types.SequencerPreviewOverlay.show_safe_areas`. ^rst-9688e4dcbbb765b0

**Safe Areas**
Shows guides indicating the video area where content can be seen across all screens.

**See also**
[Camera Safe Areas](../../../../render/cameras.md#^rst-7df71d0630542d27).
Reference anchor: `bpy.types.SequencerPreviewOverlay.show_composition_guides`. ^rst-2ec0ea908e38ed81

**Guides**
Display [composition guides](../sidebar.md#^rst-01b7e967e68ee1a9) over the preview.

Reference anchor: `bpy.types.SequencerPreviewOverlay.show_metadata`. ^rst-49b985b036cc5a34

**Metadata**
Shows [file metadata](../sidebar.md#^rst-705aec4594fd42df).

Reference anchor: `bpy.types.SequencerPreviewOverlay.show_annotation`. ^rst-b41f32e15f066bc5

**Annotations**
Shows [Annotations](../../../../interface/annotate_tool.md).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/preview/display/overlays.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/video_sequencer/preview/display/overlays.html)
