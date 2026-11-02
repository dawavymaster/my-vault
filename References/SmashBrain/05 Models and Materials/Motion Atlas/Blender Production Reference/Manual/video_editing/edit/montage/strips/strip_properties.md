---
title: "Strip Properties"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/strips/strip_properties.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/strip_properties.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/strip_properties.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Strip Properties

Section anchor. ^rst-ac0e57b3a7f23e06

**Type**
Strip type, represented by an icon.

Reference anchor: `bpy.types.Strip.name`. ^rst-ed0c8459c5506606

**Name**
A text field to adjust the name of the strip, which is shown on the strip in the timeline.

Reference anchor: `bpy.ops.sequencer.strip_color_tag_set`. ^rst-dbf53866ea964057

**Color Tag**
Strips are given a [Default Color](introduction.md#^rst-26535f1c827887f0) based on their type;
using the color tag, you can assign a custom color to help organize your sequence.

**Mute**
Uncheck to prevent the strip from producing output.

## Compositing

Section anchor. ^rst-bb57112f7d7a652f

**UI reference**
:Panel:     **Sidebar → Strip → Compositing**
**Blend**
The method for blending the current strip with strips in lower channels.
See [Blend Modes](../../../../glossary/index.md#^rst-bad9ea916d15ff43) for more information.
**Opacity**
The opacity ([alpha](../../../../glossary/index.md#^rst-d714d34d3fc1b4f7)) of the strip.

When this property is animated, the opacity is drawn as an overlay on the strip.
The overlay will look like a dark section that follows the animation curve.
This can be hidden by disabling the [F-Curves](../../../../editors/video_sequencer/sequencer/display.md#^rst-1ea8860d52ceac17).

Reference anchor: `bpy.types.StripTransform`. ^rst-00577796999e2e03

## Transform

Section anchor. ^rst-77a1be076f9ecff7

**UI reference**
:Panel:     **Sidebar → Strip → Transform**
Reference anchor: `bpy.types.StripTransform.filter`. ^rst-8050d50bd6fd5785

**Filter**
The technique used to estimate the values of pixels at non-integer coordinates within the image.

**:Auto:**
Automatically choose filter based on scaling factor.

    - No scale, no rotation, integer positions: *Nearest*
    - Scaling up by more than 2x: *Cubic Mitchell*
    - Scaling down by more than 2x: *Box*
    - Otherwise: Bilinear
- :Nearest: No interpolation; uses nearest neighboring pixel (fastest).
- :Bilinear: Interpolate between 2×2 samples.
- :Cubic Mitchell: Cubic Mitchell filter on 4×4 samples.
- :Cubic B-Spline: Cubic B-Spline filter (blurry but no ringing) on 4×4 samples.
- :Box: Averages source image samples that fall under destination pixel.

Reference anchor: `bpy.types.StripTransform.offset`. ^rst-d46331572dfc0f23

**Position X, Y**
Used to move the frames along the X and Y axis.

Reference anchor: `bpy.types.StripTransform.scale`. ^rst-f716458902e6993e

**Scale X, Y**
Scale the image on the X and Y axis.

Reference anchor: `bpy.types.StripTransform.rotation`. ^rst-b254019494c83d52

**Rotation**
Rotates the input two-dimensionally along the Z axis.

Reference anchor: `bpy.types.ImageStrip.use_flip`. ^rst-65477a3e5c87f3cf

**Mirror**
Mirrors the image along the X axis (left to right) or the Y axis (top to bottom).

Reference anchor: `bpy.types.StripCrop`. ^rst-5e6b16feb02863b1

## Crop

Section anchor. ^rst-b4e74da64f38eb23

**UI reference**
:Panel:     **Sidebar → Strip → Crop**
Used to crop the source image. Use *Top*, *Left*,
*Bottom*, and *Right* to control the number of pixels that are cropped.

## Video

Section anchor. ^rst-f769c258da3239d7

**UI reference**
:Panel:     **Sidebar → Strip → Video**
**Strobe**
Display every nth frame.
For example, if you set this to 10,  the strip will only display frames 1, 11, 21, 31, 41... of the source.

It is important to realize that this property is a float value.
This allows you to strobe effect synced exactly to a beat.

**Reverse Frames**
Plays the strip backwards starting from the last frame in the sequence.

## Color

Section anchor. ^rst-dcf5f279d93d31e9

**UI reference**
:Panel:     **Sidebar → Strip → Color**
**Saturation**
Adjusts the vividness of colors in the image.
**Multiply**
Multiplies the colors by this value. This will increase the brightness.
**Multiply Alpha**
Multiply alpha along with color channels when using the *Multiply* option.
**Convert to Float**
Converts input to float data.

Reference anchor: `vse_sidebar_strip_sound`. ^rst-7207a00bba283433

## Sound

Section anchor. ^rst-d9302471e436a2c7

**UI reference**
:Panel:     **Sidebar → Strip → Sound**
Working with sound is documented further at [bpy.types.SoundStrip](sound.md#^rst-5cc52894219f3c47).

Reference anchor: `bpy.types.SoundStrip.volume`. ^rst-c79afe26afe18693

**Volume**
Adjusts the perceived loudness or intensity of the sound.

When this property is animated, the volume is drawn as an overlay on the strip.
The overlay will look like a dark section that follows the animation curve.
This can be hidden by disabling the [F-Curves](../../../../editors/video_sequencer/sequencer/display.md#^rst-1ea8860d52ceac17).
The value is also reflected in the waveform.

Reference anchor: `bpy.types.SoundStrip.sound_offset`. ^rst-5882acbb00f05c45

**Offset**
Offset of the sound from the beginning of the strip, expressed in seconds.

Reference anchor: `bpy.types.Sound.use_mono`. ^rst-4c895ae5d1e63bb4

**Mono**
Mixdown all audio channels into a single channel.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/vse_setup_project_striptypes_sound-pan.png).
> Figure option: :align: right
> Figure option: :width: 220px
Reference anchor: `bpy.types.SoundStrip.pan`. ^rst-6058baee0b7f52de

**Pan**
Used to pan the audio between speakers in multichannel audio.
Only mono sources can be panned; if the source file is not mono, enable *Mono* to mix the channels together.

For stereo, output panning ranges from left (-1), to center (0), to right (1).

However, for surround sound outputs with more than two speakers,
the value represents the angle at which it's played if you multiply the value by 90 degrees.
0 degrees marks the point directly ahead of the listener.

Thus, to address rear speakers, you can pan with higher values. Note that -2 and 2
are identical at 180 degrees behind the listener.

As an example, 5.1 surround sound places its front speakers 30 degrees away,
and rear speakers 110 degrees away from vertical (see figure).

**Tip**
For smooth animation you can assign values outside the soft bounds,
since the angle wraps around over multiple rotations.

**Note**
The number of audio channels can be configured in the
[Audio Output](../../../../render/output/properties/output.md#^rst-c9f27e828836cb24) settings.

Reference anchor: `bpy.types.SoundStrip.pitch_correction`. ^rst-2d82a90142ea1c67

**Preserve Pitch**
When enabled, this option maintains the original pitch of the
audio even when the playback speed of the strip is changed.
When disabled, adjusting the playback speed of a sound strip also
alters its pitch (for example, slowing down lowers the pitch, and speeding up raises it).

This option is useful when synchronizing audio to video edits or animations
that require timing adjustments without affecting tone or musical key.

Reference anchor: `bpy.types.SoundStrip.show_waveform`. ^rst-ab269c468afa4e33

**Display Waveform**
Display an approximate waveform of the sound file inside of the Sound strip.
The waveform reflects strip volume and its animation using [keyframes](../../../../animation/keyframes/introduction.md).

Clipping audio, i.e. values over 100% amplitude, will be shown in red.

This option is only visible if the [Waveforms overlay](../../../../editors/video_sequencer/sequencer/display.md#^rst-1782e120af667fa7) is set to *Strip*.

Reference anchor: `sequencer-strips-properties-time`. ^rst-5f1f8e16ba2f044c

## Time

Section anchor. ^rst-d0375ee24937678e

**UI reference**
:Panel:     **Sidebar → Strip → Time**
The Time panel is used to control source and timeline position of the strip.

**Lock (padlock icon in panel header)**
Prevents the strip from being moved.

Reference anchor: `bpy.types.Strip.show_retiming_keys`. ^rst-c548458f5a7f16ef

**Show Retiming Keys**
Toggle visibility and selectability of [sequencer-editing-retiming](../editing.md#^rst-e889b5804cee7dcc).

Reference anchor: `bpy.types.Strip.channel`. ^rst-0e7e68f760611259

**Channel**
Changes the channel number, or row, of the strip.

Reference anchor: `bpy.types.Strip.frame_start`. ^rst-8a8246911a351385

**Start**
Changes the starting frame of the strip, which is the same as selecting and moving the strip.

Reference anchor: `bpy.types.Strip.frame_final_duration`. ^rst-6a1b4a5aa0d5d86d

**Duration**
Changes the length (in frames) of the strip. This works by changing the end frame,
which is the same as selecting and moving the strip's right handle.
**End**
Shows the ending time and frame of the strip.

Reference anchor: `bpy.types.Strip.frame_offset_start`. ^rst-79a217970e202a94

Reference anchor: `bpy.types.Strip.frame_offset_end`. ^rst-9f15d826d6b456e7

**Strip Offset Start/End**
Positive values will move the strip's handles inwards, making it start later than the start
of the source material and stop before its end. This lets you trim down the source material
to the part you need. You can enable the
[Offsets overlay](../../../../editors/video_sequencer/sequencer/display.md#^rst-f2105f496d7ba191)
to see the start and end of the full source file.

Negative values will move the strip's handles outwards, making it start earlier than the start
of the source material and stop after its end. This lets you show the first and/or last frame
as a frozen image for some time.

Instead of adjusting these offsets in the Sidebar, you can also drag the strip's handles.

Reference anchor: `bpy.types.MovieStrip.animation_offset_start`. ^rst-c54bacf99294dcdb

Reference anchor: `bpy.types.MovieStrip.animation_offset_end`. ^rst-6aed7e485910ae2e

Reference anchor: `sequencer-duration-hard`. ^rst-bb695854b3eee232

**Hold Offset Start/End**
Used for trimming frames off the start/end of the source material. At first sight, this
does the same as the *Strip Offset* properties, but you can in fact combine them
to hold (freeze) a frame other than the first or last one. For example, if you set the
*Hold Offset Start* to 10 and the *Strip Offset Start* to -20, the video will first show
the 11th frame of the source for 21 frames, and then play the remaining frames.

**Current Frame**
The Playhead's frame number relative to the start of the strip.

## Source

Section anchor. ^rst-32c51b024d483d38

**UI reference**
:Panel:     **Sidebar → Strip → Source**
The Source panel shows (and lets you change) the file which the strip points to,
as well as how this file should be displayed.

**Directory**
The folder containing the source file for the strip.

Reference anchor: `bpy.types.StripElement.filename`. ^rst-a8b4767f8470cffd

**Filename**
The name of the source file.
Note that file names are limited to 256 characters.
**Color Space**
The color space of the source file.

The list of color spaces depends on the active [OCIO config](../../../../render/color_management/opencolorio.md#^rst-d00792367982dbd6).
The default supported color spaces are described in detail here:
[Default OpenColorIO Configuration](../../../../render/color_management/color_spaces.md#^rst-d9e160ff99903b4e)
**Alpha Mode**
If the source file has an Alpha (transparency) channel, you can choose between
[Straight Alpha](../../../../glossary/index.md#^rst-4f809640d4352647) and [Premultiplied Alpha](../../../../glossary/index.md#^rst-333aa3170f032c3f).
**Stream Index **Movie Strip****
The video stream to use, in case there are multiple.
**Deinterlace**
Applies deinterlacing to analog video.

**Source Information**
Displays information about the strip's media.

**Resolution**
Resolution of the active strip's image output.
**FPS **Movie Strip****
The frame rate encoded into the video file.
If this value does not match the scene's [Frame Rate](../../../../render/output/properties/format.md#^rst-0f7d0b8d36df4ac8),
the perceived speed of the media will be wrong unless the speed is
[changed](effects/speed_control.md#^rst-cf45b319860ced3e) to account for the difference.

### Options for Image Strips

Section anchor. ^rst-1509aaf36ae7059d

**Directory**
The directory that contains the source file(s).

**Filename**
The name of the source file. For image sequences, this will be different for each frame.

**Change Data/Files**
Opens a File Browser to let you select a new set of images (as an alternative to modifying
the above textboxes). Same as **Strip → Inputs → Change Paths/Files**.

### Options for Sound Strips

Section anchor. ^rst-c614d9408712ba75

**Sound**
[Data-block menu](../../../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a) to select a sound.
**File Path**
Path to the file used by the selected sound [data-block](../../../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a).
**Pack**
[Pack](../../../../files/blend/packed_data.md) the sound into the blend-file.

Reference anchor: `bpy.types.Sound.use_memory_cache`. ^rst-4310e4ad2ef18e59

**Caching**
Sound file is decoded and loaded into the RAM.

**Source Information**
Displays information about the strip's media.

**Sample Rate**
The number of samples per second the audio is encoded at.
**Channels**
The number of audio channels encoded into the audio stream.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/strip_properties.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/strips/strip_properties.html)
