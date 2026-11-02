---
title: "Transitions"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/strips/transitions/index.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/transitions/index.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/transitions/index.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

# Transitions

Section anchor. ^rst-1cee2e1cc8cf861f

Transitions are a type of [Effect Strip](../effects/index.md#^rst-d633695ea1c20c78) used to blend two strips
over time. They create a smooth visual or audio change between adjacent strips,
commonly used to move from one shot to another without a hard cut.

Transitions are typically placed where two strips overlap in the timeline,
using that overlap to define the duration of the transition.

## Types of Transitions

Section anchor. ^rst-da57c41f0f0005a8

Transitions combine two input strips and interpolate between them over time.

Below is a list of available transition effect strip types:

**Contents**
> Contents option: :maxdepth: 1
> Contents option: :class: toc-list
- [Sound Crossfade](sound_crossfade.md)
- [Cross Strip](cross.md)
- [Gamma Cross Strip](gamma_cross.md)
- [Wipe Strip](wipe.md)
## Adding Transitions

Section anchor. ^rst-996c0d5dec1fca55

Transitions are added by selecting two strips and using:
**Add → Transition**.

Blender creates the transition using the overlap between the strips.
If the strips do not overlap, the last frame of each strip is used for the transition.

The length of the overlap determines the duration of the transition.

## Adjustment and Controls

Section anchor. ^rst-1f271b580dd67407

Each transition provides its own set of properties in
[Strip Properties](../strip_properties.md).
These control how the blend occurs, such as transition type,
direction, and timing.

Adjusting the overlap or trimming the transition strip changes the timing of the effect.

## Workflow Notes

Section anchor. ^rst-fd6775521f0deac4

- Transitions require two input strips.
- The transition duration is defined by the overlapping region.
- Transitions are non-destructive and can be adjusted at any time.
- Multiple transitions and effects can be combined for more complex results.
- Strip order and channel placement can affect how transitions are evaluated.

Transitions provide a simple and effective way to create smooth edits
and improve visual continuity within a sequence.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/transitions/index.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/strips/transitions/index.html)
