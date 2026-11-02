---
title: "Wipe Strip"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/strips/transitions/wipe.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/transitions/wipe.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/transitions/wipe.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `bpy.types.WipeStrip`. ^rst-a24b33fca4f81b91

# Wipe Strip

Section anchor. ^rst-3c5c810ed825e6d0

The *Wipe* transition strip can be used to transition from one strip to the next.
The wipe will have no effect if created from a single strip instead of two strips.
The duration of the wipe is the intersection of the two source strips and cannot be adjusted.
To adjust the start and end of the wipe you must adjust the temporal bounds of the source strips
in a way that alters their intersection.

## Options

Section anchor. ^rst-3704ad8064961456

**Transition**
The type of transition used.

**:Single:**
Reveals the next strip by uncovering it in a straight line moving across the image.
**:Double:**
Similar to *Single*, but uses two lines either starting from the middle of the image or the outside.
Like the blink of an eye.
**:Iris:**
Reveals the next strip through an expanding (or contracting) circle.
Like the aperture of a camera or pupil of an eye.
You can blur the transition, so it looks like ink bleeding through a paper.
**:Clock:**
Like the hands of an analog clock, it sweeps clockwise or (if Wipe In is enabled)
counterclockwise from the 9:00 position. As it sweeps, it reveals the next strip.

**Direction**
Controls whether to fade *In* or *Out*.
**Blur Width**
The width of the blur used to blur the transition.
**Angle**
Controls the angle of the line for *Single* and *Double* transition types.

**Default Fade**
Automatically calculates a linear fade over the length of the strip.

**Effect Fader**
Allows you to manually [keyframe](../../../../../animation/keyframes/index.md) a custom fade.
This can be used with different [easings](../../../../../editors/graph_editor/fcurves/properties.md#^rst-6b732e008590281b)
to fine-tune the fade in/out.

## Example

Section anchor. ^rst-b36e2e8a1a7d0f7d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_sequencer_strips_transitions_wipe_example.png).
Wipe Effect.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/transitions/wipe.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/strips/transitions/wipe.html)
