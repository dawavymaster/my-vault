---
title: "Sound Strip"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/strips/sound.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/sound.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/sound.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.SoundStrip`. ^rst-5cc52894219f3c47

# Sound Strip

Section anchor. ^rst-ffb7169cd689cdc3

A Sound strip plays audio from an external audio file or from an audio stream
contained within a movie file.

Sound strips reference the original media rather than embedding it in the
blend-file, allowing changes made in external audio editing software to be
reflected by simply reloading the file.

Multiple Sound strips can be layered to create a complete soundtrack,
including dialogue, music, ambiance, and sound effects. During playback and
rendering, overlapping Sound strips are mixed together.

To add a Sound strip, choose **Add → Sound** and select one or
more audio files in the File Browser.

If an imported file contains multiple audio streams, Blender creates a
separate Sound strip for each stream. The strips are automatically synchronized
to match the timing stored in the source file.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_sequencer_strips_sound_editing.png).
Example of sound editing.

## Working with Audio Tracks

Section anchor. ^rst-ff48d3c698d66bd6

A Sound strip behaves like any other strip in the Video Sequencer. You can
select and move it, adjust its starting offset by dragging its handles, and
split it with **K**.

Each strip has independent properties such as volume and name, allowing
dialogue, music, ambiance, and sound effects to be mixed separately.

Overlapping Sound strips are automatically mixed together during playback
and rendering. Unlike image and movie strips, lower channels do not obscure
higher ones, making the Sequencer a multi-track audio mixer.

**See also**
In the [animation-editors-playback](../../../../animation/animation_editors.md#^rst-6c6fb94a7ab009e8) menu of the Timeline you will find some options
concerning audio playback behavior.

## Waveform

Section anchor. ^rst-038f994ed4335973

The waveform of the audio is shown depending on two options:

**Overlay**
The Sequencer Overlay menu has options to show all strip wave-forms, none of them, or to use the per-strip option
described below.

**Strip**
Each strip has an option *Display Waveform*.
It is only visible when the above overlay option is set to *Use Strip Option*.

Clipping audio, i.e. values over 100% amplitude, will be shown in red in the waveform.

More strip options are documented in [Sound Sidebar Panel](strip_properties.md#^rst-7207a00bba283433).

## Animating Audio Track Properties

Section anchor. ^rst-1053c81c0c93da34

To animate Sound strips simply hit **I** over any of its values.
Examples of animating an audio strip are to fade in/out background music or to adjust volume levels.
Layered/crossed Sound strips are added together;
the lower channel does not override and cut out higher channels (unlike image and video strips).
This makes Blender an audio mixer.
By adding audio tracks and using the curves to adjust each tracks sound level,
you have an automated dynamic multi-track audio mixer!

**See also**
Sounds can be cross-faded by adding a [Sound Crossfade](transitions/sound_crossfade.md#^rst-06010e15d288b3bb) effect.

## Output

Section anchor. ^rst-b192d5b2db1e9ada

There are two ways to render out your audio.
You can either have it encoded with a video file or in its own audio file.
Read more on how to select a proper [audio format](../../../../render/output/properties/output.md#^rst-c9f27e828836cb24)
and how to start [rendering](../../../../render/output/index.md).

Reference anchor: `bpy.ops.sequencer.sound_strip_add`. ^rst-517432315b1fc78d

## Add Sound Strip

Section anchor. ^rst-d2cc99172ba8dd60

**UI reference**
:Menu:      **Add → Sound**
**Move Strips**
Use mouse to position strip in timeline immediately after adding. If this option is enabled, Start Frame and
Channel properties are not displayed.

**Start Frame**
The [Start Frame](strip_properties.md#^rst-8a8246911a351385) to place the left handle of the strip.

**Channel**
The [Channel](../../../../editors/video_sequencer/sequencer/channels.md) to place the strip.

**Relative Path**
Store the location of the image file relative to the blend-file.

**Replace Selection**
Replaces the currently selected strips with the new strip.

**Cache**
Cache the sound in memory, enables [Caching](strip_properties.md#^rst-4310e4ad2ef18e59) in the Source properties.

**Mono**
Merge all sound channels into one channel,
enables [Mono](strip_properties.md#^rst-4c895ae5d1e63bb4) in the Sound properties.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/sound.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/strips/sound.html)
