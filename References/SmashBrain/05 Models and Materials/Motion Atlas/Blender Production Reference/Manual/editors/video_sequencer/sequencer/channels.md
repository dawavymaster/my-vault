---
title: "Channels"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/video_sequencer/sequencer/channels.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/sequencer/channels.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/sequencer/channels.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Channels

Section anchor. ^rst-5480a67d6952370e

A channel is a horizontal track that's similar to a layer in an image editing program:
higher channels are displayed in front of lower ones.

Within each channel, you can create one or more
[strips](../../../video_editing/edit/montage/strips/introduction.md), which contain either
a segment of video content (a rendered scene, an external video file...)
or an [effect](../../../video_editing/edit/montage/strips/effects/index.md)
(color blending, blurring...). The X axis represents time, so the further a strip
is placed to the right, the later it will play in the final video.

While a channel can contain multiple strips, they can't overlap each other.
If you want two strips to play at the same time, you need to place them in different channels.

Reference anchor: `bpy.types.SequenceTimelineChannel`. ^rst-5d1ca6ebc5b097c1

## Channel Region

Section anchor. ^rst-9aad201267e230f0

The Channel region sits on the left side of the editor and contains the channel properties
listed below. Its visibility can be toggled with **View → Channels**.

Reference anchor: `bpy.types.SequenceTimelineChannel.name`. ^rst-3d382539c579312f

**Name**
The name of the channel. Double-click to change.

Reference anchor: `bpy.types.SequenceTimelineChannel.mute`. ^rst-c027a992679a2f11

**Mute Channel**
Disable the entire channel so that none of its strips can be seen (or heard) in the final video.
Note that you can also mute individual strips.

Reference anchor: `bpy.types.SequenceTimelineChannel.lock`. ^rst-75f6ea4f3b80f4c9

**Lock Channel**
Lock the entire channel to protect all its strips against accidental changes.
Note that you can also lock individual strips.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/sequencer/channels.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/video_sequencer/sequencer/channels.html)
