---
title: "Multiframe"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/multiframe.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/multiframe.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/multiframe.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

Reference anchor: `bpy.types.ToolSettings.use_grease_pencil_multi_frame_editing`. ^rst-95789e0747935a71

# Multiframe

Section anchor. ^rst-e5917a7ce701636c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_multiframe_panel.png).
> Figure option: :align: right
Multiframe pop-over.

Multiframe allows you to draw, edit, sculpt, or weight painting on several frames at the same time.
Extremely useful to avoid repeating a task one frame at a time when animating.

Reference anchor: `bpy.types.GPencilSculptSettings.use_multiframe_falloff`. ^rst-c569a7fb0067c47c

**Use Falloff**
When enabled, the effects on the strokes start to falloff from the current frame
as defined by a [curve widget](../interface/controls/templates/curve.md).

## Usage

Section anchor. ^rst-6e772e400cba1c25

1. Select the desired keyframes to draw, edit or sculpt at the same time.
1. Activate the Multiframe tool in the 3D Viewport's header with the toggle button (faded lines icon).
1. Once activated you can:

    - Select the points in all the selected keyframes and make your edits.
    - Start sculpting. The sculpt brushes will affect all the strokes in the selected keyframes.
    - Start weight painting. The weight paint brush will affect all the strokes in the selected keyframes.
    - Start Drawing. The new strokes will be added in all the selected keyframes.
    If you are using the Fill tool then it will be applied in all the selected keyframes.
    - When interpolating you can select the stroke from the different frames in the right order.
    Interpolate tool will use the selection order to calculate the correct stroke pairs.

**Note**
Not all operators support Multiframe mode.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/multiframe.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/multiframe.html)
