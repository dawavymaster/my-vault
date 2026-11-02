---
title: "Multicam Selector Strip"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/strips/effects/multicam.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/effects/multicam.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/effects/multicam.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

Reference anchor: `bpy.types.MulticamStrip`. ^rst-116e22edb58cac88

# Multicam Selector Strip

Section anchor. ^rst-a2b223999fbf25c1

The Multicam Selector strip is used for multi-camera editing.
Multi-camera editing is when a scene is recorded using multiple cameras from different angles
and then edited together afterwards.

## Workflow

Section anchor. ^rst-804d6637442442bd

The process of multi camera editing can be rather easy in the Video Sequencer if properly setup.
The following guide shows the basic steps to setup a basic multi camera editing workflow.

1. First you are going to want to add in each of your video strips.
1. Next, you will want to sync all your cameras by either using
    [Audio Waveforms](../sound.md) or by the movement of objects.

    **Tip**
    To make syncing strips easier you can group cameras, their audio,
    and their effects together using [Meta Strips](../../meta.md).

1. Split the editor into many [Previews](../../../../../editors/video_sequencer/preview/index.md), one for each input track.
    Then change the [Display Channel](../../../../../editors/video_sequencer/preview/sidebar.md#^rst-d1e3bf13288abafe)
    of each of the previews to the channel number of the input track.
1. Add a Multicam Selector strip *above* all the video channel tracks.

    After completing these steps you should get something similar to the following image:

    > **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_sequencer_strips_effects_multicam_example.png).
    Multi-camera editing setup.

1. Now select the Multicam strip, if you take a look at the strip options (in the Sidebar),
    you will notice, that Multicam is a rather simple effect strip:
    It just takes a selected channel as its input. That is all.
    The magic comes with the convenient keyboard layout.
1. When you select the Multicam strip, the keys **1** to **9** are mapped to the cut buttons.
    So, select the Multicam strip and start playback and press the keys
    for the correct input while watching the individual cameras.
1. You will end up with a small Multicam Selector strip for every cut.

In reality, it boils down to: watch a few seconds to see, what is coming,
watch it again and do a rough cut using the number keys.
Then fine-tune the placement by selecting the outer handles of two neighboring Multicam for A/B rolling.

**Tip**
To improve playback performance enable [Proxies](../../../../../editors/video_sequencer/sequencer/sidebar/proxy.md).

## Options

Section anchor. ^rst-3882c53302182158

**Source Channel**
The channel which the Multicam Selector gets its input from.
**Cut To**
Cuts the Multicam strip at the current frame and
changes the *Source Channel* automatically to the selected channels.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/effects/multicam.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/strips/effects/multicam.html)
