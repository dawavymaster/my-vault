---
title: "Effect Strips"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/strips/effects/index.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/effects/index.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/effects/index.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `sequencer-effects-index`. ^rst-d633695ea1c20c78

# Effect Strips

Section anchor. ^rst-a966d19eb7891e63

Effect Strips are special strips in the [Video Sequencer](../../../../../editors/video_sequencer/index.md) that generate
or modify the visual output based on other strips in the timeline. Unlike regular media strips,
they do not represent source footage. Instead, they apply operations such as transitions,
filters, compositing, or procedural generation.

Effect Strips are commonly used to blend clips together, adjust color, add stylized effects,
or create entirely new visual elements directly within the Video Sequence Editor (VSE).

## Types of Effects

Section anchor. ^rst-c59e1d302ef4f0a9

Effect Strips operate in different ways depending on their type:

- **Single-Input Effects** --
Modify a single strip, such as applying color correction or adding a glow.
- **Dual-Input Effects** --
Combine two strips together, commonly used for transitions such as crossfades or wipes.
- **Generator Effects** --
Create new content without requiring an input strip, such as color backgrounds or text.

Below is a list of available effect strip types:

**Contents**
> Contents option: :maxdepth: 1
> Contents option: :class: toc-list
- [Multicam Selector Strip](multicam.md)
-----

**Contents**
> Contents option: :maxdepth: 1
> Contents option: :class: toc-list
- [Speed Control Strip](speed_control.md)
- [Glow Strip](glow.md)
- [Gaussian Blur Strip](blur.md)
-----

**Contents**
> Contents option: :maxdepth: 1
> Contents option: :class: toc-list
- [Add Strip](add.md)
- [Subtract Strip](subtract.md)
- [Multiply Strip](multiply.md)
- [Alpha Over & Alpha Under Strips](alpha_over_under.md)
- [Color Mix Strip](color_mix.md)
Reference anchor: `bpy.ops.sequencer.effect_strip_add`. ^rst-69c5df1edc13e44f

## Adding Effect Strips

Section anchor. ^rst-f610f12e393bf1bf

Effect Strips can be added in the Timeline by selecting one or more strips and using
**Add → Effect Strip**.

The available effect types depend on the number of selected strips:

- No selection: Generator effects are available.
- One strip selected: Single-input effects are available.
- Two strips selected: Dual-input effects are available.

The resulting Effect Strip appears in the timeline and can be moved, trimmed,
and adjusted like any other strip.

## Adjustment and Controls

Section anchor. ^rst-de989bc1c0dd5976

Each Effect Strip provides its own set of properties in
[Strip Properties](../strip_properties.md).
These properties control how the effect is applied, such as blending modes,
influence, or effect-specific parameters.

Effect Strips are evaluated based on their position in the timeline.
Their placement, overlap, and channel order can significantly influence the final result.

## Workflow Notes

Section anchor. ^rst-99d4d3dda9555545

- Effect Strips are non-destructive and can be adjusted at any time.
- Multiple effects can be stacked to create more complex results.
- Higher channel strips typically override lower ones.
- Some effects require precise strip alignment to work correctly (for example, transitions).

Effect Strips provide a flexible way to perform editing and compositing tasks directly in the VSE,
reducing the need to switch to other editors for many common workflows.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/effects/index.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/strips/effects/index.html)
