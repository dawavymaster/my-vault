---
title: "Time Offset Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modifiers/edit/time_offset.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/edit/time_offset.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/edit/time_offset.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Grease Pencil Modifiers; Time Offset Modifier
Reference anchor: `bpy.types.GreasePencilTimeModifier`. ^rst-b5579abf4182c875

# Time Offset Modifier

Section anchor. ^rst-714c8400137c9ed0

The *Time Offset* Modifier applies a temporal offset to Grease Pencil keyframes on your timeline.
If you have duplicated a Grease Pencil object you can use the Time Offset Modifier on the copies to
desynchronize their animation. This can give more natural looking results.

Using the Time Offset Modifier it's possible to have Grease Pencil frame ranges play back as repeating loops.
Traditionally, 2D animation that uses looped drawings includes characters walking, rising smoke, and falling
rain.
In Fixed Frame mode the Time Offset Modifier can display drawings on your timeline entirely independently of
the playhead position.

This can be handy for displaying drawings that will appear often in your animation. Think of switching between
predefined mouth shapes for instance.

## Options

Section anchor. ^rst-413baf9edf874905

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_deform_time-offset_panel.png).
> Figure option: :align: right
Time Offset Modifier.

**Mode**
**:Regular:**
Offsets keyframes in the default animation playback direction (playhead moving from left to right).
**:Reverse:**
Offsets keyframes in reversed animation playback direction (playhead moving from right to left).
**:Fixed Frame:**
The Frame parameter determines which frame is displayed. This value needs to be animated in order to
have the displayed frame change during playback.

**Frame**
The number of the frame to display.

**:Ping Pong:**
Loop back and forth animation.
**:Chain:**
It allows to combine the different Modes consecutively.

**Repeat**
Number of cycle repeats

**Frame Offset**
The number of frames to offset the original keyframes by.

**Scale**
Controls the speed of the frames playback. 1 is equal to the actual frame rate, could be positive (faster)
or negative (slower).

**Keep Loop**
Moves end frame to the animation start to keep animation in a loop.

### Custom Range

Section anchor. ^rst-93e91d5edfdde20e

When enabled, the animation playback is restricted only to a frame range.

**Frame Start/End**
Sets the range start and end frames.

### Influence

Section anchor. ^rst-3f7d8dddb359a33e

See [grease-pencil-modifier-influence-filters](../introduction.md#^rst-97a8e21366dc8e0b).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/edit/time_offset.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/edit/time_offset.html)
