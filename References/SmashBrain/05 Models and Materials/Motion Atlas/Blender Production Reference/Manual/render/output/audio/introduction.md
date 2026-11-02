---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/output/audio/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/audio/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/audio/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.sound.mixdown`. ^rst-a89c3ccbf5c6d3b0

# Introduction

Section anchor. ^rst-c6786ff71aeb56f1

Audio can be rendered from the [topbar-render](../../../interface/window_system/topbar.md#^rst-b284079b2d793669).

## Options

Section anchor. ^rst-c0b404b0a36e550d

**Relative Path**
Select the file path relative to the blend-file.

**Accuracy**
Sample accuracy, important for animation data (the lower the value, the more accurate).

**Container**
See [here](../../../files/media/video_formats.md).

**Channels**
The number of audio source "locations" to encode.
Each channel can be mixed to a separate file by enabling *Split Channels* (see below).

- :Mono: Output a single audio channel.
- :Stereo: Output two audio channels; typically a left and right channel.
- :Stereo LFE: Output a two audio channels with a "low-frequency effects" channel for frequencies below 120.
:4 Channels: Output a four audio channels.
:5.1 Surround:  Output a five audio channels with one LFE (low-frequency effects) channel.
:6.1 Surround: Output a six audio channels with one LFE (low-frequency effects) channel.
:7.1 Surround: Output a seven audio channels with one LFE (low-frequency effects) channel.

**Format**
Some *Audio Containers* also have option to choose a codec.
For more information see [here](../../../files/media/video_formats.md).

**Sample Rate**
Sets the audio [sampling rate ](https://en.wikipedia.org/wiki/Sampling_%28signal_processing%29#Sampling_rate).

**Split Channels**
Each audio channel will be rendered into a separate file.

**See also**
- See [Scene Audio](../../../scene_layout/scene/properties.md#^rst-e903b13d9b6176d2) settings.
- See [Audio Output](../properties/output.md#^rst-c9f27e828836cb24) settings.
- See [Audio Preferences](../../../editors/preferences/system.md#^rst-b4d389f1f8e158ad).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/audio/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/output/audio/introduction.html)
