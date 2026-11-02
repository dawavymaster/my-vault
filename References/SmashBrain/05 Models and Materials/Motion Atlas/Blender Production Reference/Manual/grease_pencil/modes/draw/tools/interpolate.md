---
title: "Interpolate"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/draw/tools/interpolate.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/interpolate.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/interpolate.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `tool-grease-pencil-draw-interpolate`. ^rst-e09964cf47556258

# Interpolate

Section anchor. ^rst-443f4b19b0eb2e01

**UI reference**
:Mode:      Draw Mode
:Tool:      **Toolbar → Interpolate**
The *Interpolate* tool creates an in-between keyframe
by interpolating strokes between the previous and next Grease Pencil keyframes.
When used on a frame between two keyframes, clicking and dragging will add a new *breakdown* keyframe,
interpolating the stroke's shape based on the drag distance.

This allows artists to manually control how strokes evolve between poses or drawings,
providing fine control over the interpolation result.

**Note**
When interpolating between curves of different types, a priority system determines which curve type is used.
The priority from highest to lowest is: *NURBS* --> *Bézier* --> *Catmull-Rom* --> *Polyline*.

## Usage

Section anchor. ^rst-a785f580062052e8

1. Place the timeline playhead between two existing Grease Pencil keyframes.
1. In the 3D Viewport, click and drag left to right to set the desired interpolation factor.
1. Release the mouse button to confirm and create a new *breakdown keyframe*.

The resulting keyframe contains strokes that are interpolated between the neighboring keyframes
according to the chosen factor.

## Tool Settings

Section anchor. ^rst-5d18086bf8f84d33

**Layer**
Restrict interpolation to either the *Active Layer* or *All Layers*.

**Only Selected (**Edit Mode**)**
When enabled, only selected strokes will be interpolated.

**Exclude Breakdowns**
Exclude existing [Breakdown keyframes](../../../../animation/keyframes/introduction.md#^rst-5e9050e08f13ade5) from being used as interpolation extremes.

**Flip Mode**
Reverses the interpolation direction, swapping the start and end strokes.
*Automatic* mode attempts to determine the correct direction for each stroke automatically.

**Smooth**
The amount of smoothing applied to interpolated strokes to reduce jitter or visual noise.

**Iterations**
The number of times smoothing is applied to newly created strokes.
Higher values result in smoother interpolation but may reduce shape fidelity.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/interpolate.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/draw/tools/interpolate.html)
