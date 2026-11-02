---
title: "Interpolation"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/animation/interpolation.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/animation/interpolation.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/animation/interpolation.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Interpolation

Section anchor. ^rst-f88dbde2490b2816

## Interpolate

Section anchor. ^rst-e968467967bfc5b7

**UI reference**
:Mode:      Draw and Edit Modes
:Tool:      **Toolbar → Interpolate**
:Shortcut:  **Ctrl-E**
When you are animating simple shapes you can use the interpolate tool
to automatically add new breakdown keyframes.

See [Interpolate tool](../modes/draw/tools/interpolate.md#^rst-e09964cf47556258) for more details.

## Interpolate Sequence

Section anchor. ^rst-e97bd8894d301107

**UI reference**
:Mode:      Draw and Edit Modes
:Menu:      **Header → Interpolate**
:Shortcut:  **Shift-Ctrl-E**
Interpolate strokes between the previous and next keyframe by adding *multiple* keyframes.
When you are on a frame between two keyframes and click the sequence button
a breakdown keyframe will be added on every frame between the previous and next keyframe.

**Step**
The number of frames between generated interpolated frames.
**Layer**
Restrict the interpolation to Active or All layers.
**Only Selected **Edit Mode****
When enabled, only selected strokes will be interpolated.
**Exclude Breakdowns**
Exclude existing [Breakdowns keyframes](../../animation/keyframes/introduction.md#^rst-5e9050e08f13ade5) as interpolation extremes.
**Flip Mode**
Invert strokes start and end. Automatic will try to found the right mode for every stroke.
**Smooth**
Amount of smoothing to apply to interpolated strokes for reducing jitter/noise.
**Iterations**
Number of time to smooth newly created strokes.
**Type**
Interpolation method to use for the sequence.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/animation/interpolation.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/animation/interpolation.html)
