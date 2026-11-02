---
title: "Frame Range"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/output/properties/frame_range.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/properties/frame_range.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/properties/frame_range.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Frame Range

Section anchor. ^rst-734b497b30589c80

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_output_properties_frame_range_panel.png).
Frame Range panel.

This panel defines how long an animation will last in terms of frames.
Frames can be divided by the scene's [Frame Rate](format.md#^rst-0f7d0b8d36df4ac8)
to get the animation duration in terms of time.
For example, a 250 frame animation at a frame rate of 30 will last 8.3 seconds.

Reference anchor: `bpy.types.Scene.frame_start`. ^rst-4c055037bcb2bdf1

Reference anchor: `bpy.types.Scene.frame_end`. ^rst-1e162b2374cd711b

**Frame Start, End**
Set the *Start* and *End* frames for [Rendering Animations](../animation.md).

Reference anchor: `bpy.types.Scene.frame_step`. ^rst-048111c248224b06

**Step**
Controls the number of frames to advance for each frame rendered, a value above 1 skips frames.
This is also used when viewing rendered animations.

## Time Stretching

Section anchor. ^rst-e0e5f4f42e79f6c8

Use to remap the length of an animation; making it run slower or faster.
The *Old* and *New* settings may either be used as absolute values or as a ratio:
For example, setting *Old* to a value of 2 and *New* to 1 will run the animation twice as fast.

**Warning**
Using *Time Stretching* will not influence the *Start* or *End* frames set above,
so make sure that your animation is not cut off or has extraneous still frames at the end.

Reference anchor: `bpy.types.RenderSettings.frame_map_old`. ^rst-32163d68ab4c0c8c

**Old**
The length in frames of the original animation.

Reference anchor: `bpy.types.RenderSettings.frame_map_new`. ^rst-afa36b46b4660cf1

**New**
The length in frames the new animation will last.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/properties/frame_range.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/output/properties/frame_range.html)
