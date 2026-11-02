---
title: "Output"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/output/properties/output.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/properties/output.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/properties/output.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.RenderSettings.save_output`. ^rst-1357b87c69ca4dac

# Output

Section anchor. ^rst-75ac0e38c0920c7c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_output_properties_output_panel.png).
Output panel.

This panel defines where rendered images and animations are saved, along with
their output format and quality settings.

By default, animation renders are saved automatically, while still renders are
not. Still images must be saved manually from the [Image Editor](../../../editors/image/index.md)
or written using a [File Output Node](../../../compositing/types/output/file_output.md).

The automatic saving of renders can be toggled using the checkbox in the panel header.

When enabled, Blender behaves in the standard way: still renders (**F12**)
are not saved automatically, while animation renders (**Ctrl-F12**) are
written to the configured output path.

When disabled, Blender does not write render output from this panel and instead
relies on other systems. For animation renders, if the
[Video Sequencer](../../../editors/video_sequencer/index.md) is active and no alternative output is
available, an error is raised. Otherwise, if compositing is enabled, active
[File Output Node](../../../compositing/types/output/file_output.md) nodes are used to save the result.
If no such nodes exist, an error is reported.

Playblast operations also require an active output method. Both *Render
Playblast* and *Render Playblast on Keyframes* will raise an error when render
output is disabled in this panel.

Reference anchor: `bpy.types.RenderSettings.filepath`. ^rst-06d7c92453296713

**File Path**
Choose the location to save rendered frames.

When rendering an animation,
the frame number is appended at the end of the file name with four padded zeros (e.g. `image0001.png`).
You can set a custom padding size by adding the appropriate number of `#` anywhere in the file name
(e.g. `image_##_test.png` translates to `image_01_test.png`).

This setting expands [files-blend-relative_paths](../../../files/blend/open_save.md#^rst-8b56efee114c5ecc)
where a `//` prefix represents the directory of the current blend-file.

Reference anchor: `bpy.types.RenderSettings.use_file_extension`. ^rst-65290f1fb74be175

**Saving -- File Extensions**
Adds the correct file extensions per file type to the output files.

Reference anchor: `bpy.types.RenderSettings.use_render_cache`. ^rst-5a41250e8b8cdddf

**Saving -- Cache Result**
Saves the rendered view layers and their [passes](../../layers/passes.md) to a multi-layer OpenEXR image.
The Compositor can then use this file to improve performance, especially for heavy compositing.

The image is stored in the *Render Cache* folder as specified in the
[File Paths Preferences](../../../editors/preferences/file_paths.md).
You can also load it back into the Image Editor's Render Result, even after closing
and reopening Blender; see [Open Cached Render](../../../editors/image/editing.md#^rst-f00366baa2794b68).

Reference anchor: `bpy.types.ImageFormatSettings.media_type`. ^rst-b938f0c4db0be492

**Media Type**
The type of media to save.

**:Image:**
Saves each input as a separate image file.
Each input can use its own image format settings.
**:Multi-Layer EXR:**
Saves all inputs together in a single multi-layer OpenEXR file.
**:Video:**
Encodes each frame into a video container.
Encoding options can be found in the [Encoding](output.md#^rst-eb11d8de2287bfcd) panel.

Reference anchor: `bpy.types.ImageFormatSettings.file_format`. ^rst-e999f800ab00f20e

**File Format **Image****
Choose the image file format to save to. Based on which format is used,
other options such as channels, bit depth and compression level are available.
See [saving images](../../../files/media/image_formats.md#^rst-12daaae9eacef16c) for list of image encoding options.

Reference anchor: `bpy.types.ImageFormatSettings.color_mode`. ^rst-cb035271787a39ac

**Color **Image** **Multi-Layer EXR****
The color format to save the image or video to.
This setting is used by some formats to optimize how much data is written to the file.
Note, *RGBA* is not available for all image formats, check the list above for details.

- :BW: Saves the image using grayscale colors.
- :RGB: Saves red, green and blue channels
- :RGBA: Saves red, green, blue and alpha channels.

Reference anchor: `bpy.types.RenderSettings.use_overwrite`. ^rst-3e379a7fc25d089a

**Image Sequence -- Overwrite **Image** **Multi-Layer EXR****
Overwrite existing files when rendering.

Reference anchor: `bpy.types.RenderSettings.use_placeholder`. ^rst-25be98a1267745d6

**Image Sequence -- Overwrite **Image** **Multi-Layer EXR****
Create empty placeholder frames while rendering.

**Hint: Primitive Render Farm**
An easy way to get multiple machines to share the rendering workload is to:

- Set up a shared directory over a network file system.
- Disable *Overwrite*, enable *Placeholders* in the Render *Output* panel.
- Start as many machines as you wish rendering to that directory.

Reference anchor: `render-output-color-management-panel`. ^rst-967082b448784d60

## Color Management

Section anchor. ^rst-9f46ce348dacfe35

This panel controls how [Color Management](../../color_management/index.md) is applied when saving images.

Reference anchor: `bpy.types.ImageFormatSettings.color_management`. ^rst-78cc5e8d06aa077d

**:Follow Scene:**
Uses the same color management settings defined by the active Scene.
These properties are defined in the Render Settings
**:Override:**
Uses custom color management settings defined by the properties below in the panel;
disregarding any color management settings set at the Scene level.

For a detailed description of color management properties,
see the [Color Management](../../color_management/displays_views.md#^rst-de9beb5f690a2590) page.

Reference anchor: `render-output-pixel-density-panel`. ^rst-ba3c43fea6e9579d

Reference anchor: `bpy.types.RenderSettings.ppm_base`. ^rst-a413eb43588ab698

Reference anchor: `bpy.types.RenderSettings.ppm_factor`. ^rst-10a568aa5e8acdec

## Pixel Density

Section anchor. ^rst-2ec15f39dad67b20

The pixel density (often called [PPI](../../../glossary/index.md#^rst-803a302cac75e019) or [DPI](../../../glossary/index.md#^rst-01476b5f1dbd2771)) controls the intended physical size for an image.
This is often used for printing or the physical size when loaded into desktop publishing software.

The X/Y density is calculated using the render X/Y aspect,
making these values useful for storing the aspect ratio of non-square pixels.

The pixel-density is meta-data which doesn't impact the quality of the image.

**See also**
[Pixel Density support for image formats](../../../files/media/image_formats.md#^rst-3102f878eec45247)
Reference anchor: `render-output-video-encoding-panel`. ^rst-9e39b998b361672a

Reference anchor: `bpy.types.FFmpegSettings`. ^rst-8142eb96ebf4df75

## Encoding

Section anchor. ^rst-eb11d8de2287bfcd

**UI reference**
:Panel:     **Properties → Output → Encoding**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_output_properties_output_video-encoding-panel.png).
Encoding panel.

Here you choose which video container, codec, and compression settings you want to use.
With all of these compression choices, there is a trade-off between file size,
compatibility across platforms, and playback quality.
In the header, you can use the presets, which choose optimum settings for you for that type of output.

**Tip**
When you view the [System Console](../../../advanced/command_line/index.md),
you can see some of the output of the encoding process.
You will see even more output if you execute Blender as [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/properties/output.rst).

Reference anchor: `bpy.types.FFmpegSettings.format`. ^rst-fcd1b9d4870f97fd

**Container**
Video container or file type. For a list of all available options, see
[video formats](../../../files/media/video_formats.md).

Reference anchor: `bpy.types.FFmpegSettings.use_autosplit`. ^rst-2ee6b7e91b6e1c5f

**Autosplit Output**
If your video is huge and exceeds 2GiB, enable Autosplit Output.
This will automatically split the output into multiple files after the first file is 2GiB in size.

### Video

Section anchor. ^rst-5ec14acb972f4e28

Reference anchor: `bpy.types.FFmpegSettings.codec`. ^rst-d3acd7afc2140bc8

**Video Codec**
Chooses the method of compression and encoding.
For a list of all available options see [video formats](../../../files/media/video_formats.md).

**Note: Standards**
Some containers and codecs are not compatible with each other,
so if you are getting errors check that your container and codec are compatible.
Like containers and codecs are sometimes not compatible with each other, some codecs
do not work with arbitrary dimensions. So, try to stick with common dimensions
or research the limitations of the codec you are trying to use.

**Color Depth**
The exponent value (with base two) for how many colors can be represented within a single color channel.
A higher bit depth will allow more possible colors, reducing banding, and increasing precision.
Yet a higher bit depth will increase memory usage exponentially.

Note, not all file formats support every color depth configuration.

**:8:**
Allows 256 levels per channel, resulting in approximately 16.7 million total colors (RGB).
This is the most common format for on-screen graphics and standard video.
**:10:**
Allows 1,024 levels per channel, resulting in over 1 billion total colors (RGB).

*Available for H.264, H.265, and AV1 codecs.*
**:12:**
Allows 4,096 levels per channel, resulting in over 68 billion total colors (RGB).

*Available for H.265 and AV1 codecs.*

Reference anchor: `bpy.types.FFmpegSettings.ffmpeg_prores_profile`. ^rst-2ea16fb392ad7de4

**Profile **ProRes****
Determines the quality, compression, and data rate of the encoded video.

**:ProRes 422 Proxy:**
Lowest data rate and quality.
Useful for offline editing or situations where storage and speed are critical.
**:ProRes 422 LT:**
Lower data rate than standard ProRes 422 with reasonable quality.
Suitable for editing and draft reviews.
**:ProRes 422:**
Standard quality with good balance between image fidelity and file size.
Recommended for general workflows.
**:ProRes 422 HQ:**
Higher quality and data rate than standard ProRes 422.
Preferred for broadcast and high-end post-production.
**:ProRes 4444:**
Supports full-resolution RGB and alpha channels.
Suitable for compositing and visual effects pipelines.
**:ProRes 4444 XQ:**
Highest quality ProRes format.
Maintains maximum color detail and dynamic range, ideal for color grading and VFX.

Reference anchor: `bpy.types.FFmpegSettings.constant_rate_factor`. ^rst-3ff5c727b824cb63

**Output Quality**
These are preset [Rate](output.md#^rst-401a9509c3d14cd8).

Reference anchor: `bpy.types.FFmpegSettings.custom_constant_rate_factor`. ^rst-aaa03198da704731

**CRF **Custom Quality****
Constant Rate Factor (CRF). A smaller CRF results in better video quality but larger file size.
The range of allowed CRF values is dependent on the codec.
They are: 0-51 for AV1, H.264 and H.265/HEVC; 0-63 for WebP/VP9 and 1-31 for MPEG-4/DivX.
CRF values outside the allowed range are clamped to the nearest allowed value.
A CRF value of 0 results in lossless encoding.

Reference anchor: `bpy.types.FFmpegSettings.ffmpeg_preset`. ^rst-70b8a6e7d1aff499

**Encoding Speed**
Presets to change between a fast encode (bigger file size) and more compression (smaller file size).

Reference anchor: `bpy.types.FFmpegSettings.gopsize`. ^rst-67eeec3c203446ca

**Keyframe Interval**
The number of pictures per [Group of Pictures ](https://en.wikipedia.org/wiki/Group_of_pictures).
Set to 0 for "intra_only", which disables [inter-frame ](https://en.wikipedia.org/wiki/Inter-frame) video.
A higher number generally leads to a smaller file but needs a higher-powered device to replay it.

Reference anchor: `bpy.types.FFmpegSettings.use_max_b_frames`. ^rst-919f2feebedf70d4

**Max B-frames**
Enables the use of [B-frames](../../../glossary/index.md#^rst-2aa17a992d4c8ec5).

Reference anchor: `bpy.types.FFmpegSettings.max_b_frames`. ^rst-cec9bafacf67782a

**Interval**
The maximum number of [B-frames](../../../glossary/index.md#^rst-2aa17a992d4c8ec5) between non-B-frames.

#### Rate

Section anchor. ^rst-401a9509c3d14cd8

Reference anchor: `bpy.types.FFmpegSettings.video_bitrate`. ^rst-b235fb7134a34bee

**Bitrate**
Sets the average [bit rate ](https://en.wikipedia.org/wiki/Bit_rate) (quality),
which is the count of binary digits per frame.
See also: [FFmpeg -b:v ](https://ffmpeg.org/ffmpeg.html#Description).

Reference anchor: `bpy.types.FFmpegSettings.minrate`. ^rst-278728a8bd7acb3b

Reference anchor: `bpy.types.FFmpegSettings.maxrate`. ^rst-dbec21ae848f5608

**Minimum / Maximum**
Video files can use what is called variable bit rate (VBR).
This is used to give some segments of the video less compressing to frames that need more data
and less to frames with less data. This can be controlled by the *Minimum* and *Maximum* values.

Reference anchor: `bpy.types.FFmpegSettings.buffersize`. ^rst-6c4f018b246c06ce

**Buffer**
The [decoder bitstream buffer ](https://en.wikipedia.org/wiki/Video_buffering_verifier) size.

Reference anchor: `bpy.types.FFmpegSettings.muxrate`. ^rst-175b5b63ba470e95

**Mux Rate**
Maximum bit rate of the multiplexed stream.
[Multiplexing ](https://www.afterdawn.com/glossary/term.cfm/multiplexing)
is the process of combining separate video and audio streams into a single file,
similar to packing a video file and MP3 audio file in a zip-file.

Reference anchor: `bpy.types.FFmpegSettings.packetsize`. ^rst-b2b3637c7e0791d6

**Mux Packet Size**
Reduces data fragmentation or muxer overhead depending on the source.

Reference anchor: `render-output-video-encoding-audio`. ^rst-c9f27e828836cb24

### Audio

Section anchor. ^rst-01a97aa628af480f

These settings change how sound is exported while rendering.
To control how sound is played back from within Blender, see the audio settings
in the [Preferences](../../../editors/preferences/system.md#^rst-b4d389f1f8e158ad).

Reference anchor: `bpy.types.FFmpegSettings.audio_codec`. ^rst-d05a3c3bb8f93138

**Audio Codec**
Audio format to use. For a list of all available options, see
[video formats](../../../files/media/video_formats.md).

Reference anchor: `bpy.types.FFmpegSettings.audio_channels`. ^rst-9e8b549500f8ce27

**Audio Channels**
The number of audio source "locations" to encode.

- :Mono: Output a single audio channel.
- :Stereo: Output two audio channels; typically a left and right channel.
:4 Channels: Output a four audio channels.
:5.1 Surround:  Output a five audio channels with one LFE (low-frequency effects) channel.
:7.1 Surround: Output a seven audio channels with one LFE (low-frequency effects) channel.

Reference anchor: `bpy.types.FFmpegSettings.audio_mixrate`. ^rst-f1daf4efc9e7395c

**Sample Rate**
Sets the audio [sampling rate ](https://en.wikipedia.org/wiki/Sampling_%28signal_processing%29#Sampling_rate).

Reference anchor: `bpy.types.FFmpegSettings.audio_bitrate`. ^rst-dddc5a1325c9f772

**Bitrate**
For each codec, you can control the bit rate (quality) of the sound in the movie.
Higher bit rates are bigger files that stream worse but sound better.
Use powers of 2 for compatibility.

Reference anchor: `bpy.types.FFmpegSettings.audio_volume`. ^rst-551b3c4c07aa5413

**Volume**
Sets the output volume of the audio.

### Tips

Section anchor. ^rst-78d4c474de3f2f20

**Tip**
The choice of video format depends on what you are planning to do.

It's not recommended to render directly to a video format in the first instance.
If a problem occurs while rendering, the file might become unplayable and you will
have to re-render all frames from the beginning. If you first render out a set
of static images such as the default PNG format or the higher-quality OpenEXR
(which can retain HDR pixel data), you can combine them as
an [Image Strip](../../../video_editing/edit/montage/strips/image.md)
in the Video Sequencer. This way, you can easily:

- Restart the rendering from the place (the frame) where any problem occurred.
- Try out different video encoding options in seconds,
rather than minutes or hours as encoding is usually much faster than rendering the 3D scene.
- Enjoy the rest of the features of the Video Sequencer, such as adding
[Image Strips](../../../video_editing/edit/montage/strips/image.md)
from previous renders, audio, video clips, etc.

**Tip**
You shouldn't post-process a lossy-compressed file as the compression artifacts may become visible.
Lossy compression should be reserved as a final 'delivery format'.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/properties/output.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/output/properties/output.html)
