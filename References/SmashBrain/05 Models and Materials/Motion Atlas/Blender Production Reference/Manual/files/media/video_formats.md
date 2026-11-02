---
title: "Supported Video & Audio Formats"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/media/video_formats.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/media/video_formats.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/media/video_formats.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Supported Video & Audio Formats

Section anchor. ^rst-c4900a694e9f3f25

Blender uses [FFmpeg ](https://ffmpeg.org/) to handle video encoding and decoding.
These formats are primarily used to compress rendered image sequences into playable movies.

A video file is typically composed of:

* A **container** -- wraps video, audio, and metadata into a single file.
* A **video codec** -- compresses the video stream.
* An **audio codec** -- compresses the audio stream (optional).

Reference anchor: `files-video-containers`. ^rst-0b9ec316f9f82bcb

## Supported Video Containers

Section anchor. ^rst-e55d1e6d00fa623c

The container stores encoded streams but does not define how they are compressed.

**:[MPEG-4 ](https://en.wikipedia.org/wiki/MPEG-4):**
While also referring to a family of codecs, MPEG-4 is a container format
capable of storing video and audio streams encoded with various codecs.
It is widely supported across modern software and hardware.

File Extensions: `.mp4`, `.mpg`, `.mpeg`
**:[Matroska ](https://en.wikipedia.org/wiki/Matroska):**
A free open-standard container format capable of holding multiple
video, audio, subtitle, and metadata tracks in a single file.

File Extension: `.mkv`
**:[WebM ](https://en.wikipedia.org/wiki/WebM):**
A free open-standard container designed primarily for web streaming.
This container supports VP9 or AV1 video and Vorbis or Opus audio codecs.

File Extension: `.webm`

-----

**:[AVI ](https://en.wikipedia.org/wiki/Audio_Video_Interleave):**
One of the earliest and most widely used video container formats,
derived from the Resource Interchange File Format (RIFF).

File Extension: `.avi`
**:[DV ](https://en.wikipedia.org/wiki/DV):**
A digital video container used by many legacy camcorders.
This container enforces the DV video codec and stores audio uncompressed.

File Extension: `.dv`
**:[Flash ](https://en.wikipedia.org/wiki/Flash_Video):**
A container format formerly used for internet video delivery
through Adobe Flash Player. This container enforces specific codecs.

File Extension: `.flv`
**:[MPEG-1 ](https://en.wikipedia.org/wiki/MPEG-1):**
A container format for lossy video and audio compression.
It enforces the MPEG-1 codec family.

File Extensions: `.mpg`, `.mpeg`
**:[MPEG-2 ](https://en.wikipedia.org/wiki/MPEG-2):**
A container used for DVD and broadcast video.
It enforces MPEG-2 encoding for video and associated audio streams.

File Extensions: `.dvd`, `.vob`, `.mpg`, `.mpeg`
**:[Ogg ](https://en.wikipedia.org/wiki/Ogg):**
A free open-standard container capable of holding multiple
video, audio, subtitle, or metadata streams.

File Extensions: `.ogg`, `.ogv`
**:[QuickTime ](https://en.wikipedia.org/wiki/.mov):**
A multi-track container format. It shares many codecs with MP4.
While largely interchangeable in some workflows, MP4 is more widely supported.

File Extension: `.mov`

Reference anchor: `files-video-codecs`. ^rst-516cefe18b3b8280

## Supported Video Codecs

Section anchor. ^rst-a3fd3834418ddf7a

Codecs compress video and audio data to reduce file size and enable continuous playback.

*Lossy* codecs reduce file size by discarding some data.
They produce smaller files at the expense of image or audio quality.

*Lossless* codecs preserve all original data while still applying compression.
They result in larger files but maintain full fidelity.

Some codecs are optimized for distribution and streaming (e.g., H.264, AV1),
while others are designed for editing and intermediate workflows (e.g., ProRes, DNxHD).

Because codecs are required for both encoding and decoding,
they must be available on both the system creating the file and the device playing it.

Not all codecs are available in all containers.

- :No Video: For audio-only encoding.
**:[AV1 ](https://en.wikipedia.org/wiki/AV1):**
A free open-standard lossy video compression format designed as a successor to VP9.
Offers high compression efficiency and supports HDR output.
**:[H.264 ](https://en.wikipedia.org/wiki/Advanced_Video_Coding):**
A widely used lossy codec offering a strong compression-to-quality ratio.
Common for streaming and general delivery.

**:[H.265 / HEVC ](https://en.wikipedia.org/wiki/High_Efficiency_Video_Coding):**
An improved successor to H.264 with better compression efficiency.
Supports HDR output and higher bit depths.
**:[WEBM / VP9 ](https://en.wikipedia.org/wiki/VP9):**
A free open-standard lossy video codec widely used for internet streaming.
Supports alpha channel transparency.

-----

**:[DNxHD ](https://en.wikipedia.org/wiki/Avid_DNxHD):**
Intended as an intermediate editing format.
Can operate in either lossy or lossless modes.
**:[DV ](https://en.wikipedia.org/wiki/DV):**
See [Containers](video_formats.md#^rst-0b9ec316f9f82bcb).
**:[FFmpeg video codec #1 ](https://en.wikipedia.org/wiki/FFV1):**
A lossless intra-frame video codec.
Supports alpha channel transparency.
**:[Flash Video ](https://en.wikipedia.org/wiki/Flash_Video):**
See [Containers](video_formats.md#^rst-0b9ec316f9f82bcb).
**:[HuffYUV ](https://en.wikipedia.org/wiki/Huffyuv):**
A lossless codec designed to replace uncompressed YCbCr capture formats.
**:[MPEG-1 ](https://en.wikipedia.org/wiki/MPEG-1):**
See [Containers](video_formats.md#^rst-0b9ec316f9f82bcb).
**:[MPEG-2 ](https://en.wikipedia.org/wiki/MPEG-2):**
See [Containers](video_formats.md#^rst-0b9ec316f9f82bcb).
**:[MPEG-4(DivX) ](https://en.wikipedia.org/wiki/MPEG-4):**
A lossy codec extending MPEG standards with additional compression features.
**:[ProRes ](https://en.wikipedia.org/wiki/Apple_ProRes):**
A high-quality, visually lossless codec commonly used in professional post-production.

Supports configurable [Profile](../../render/output/properties/output.md#^rst-2ea16fb392ad7de4).

**:[PNG ](https://en.wikipedia.org/wiki/Portable_Network_Graphics):**
Stores each frame as an independent image in the stream.
Lossless and supports alpha channel transparency.
**:[QuickTime Animation ](https://en.wikipedia.org/wiki/QuickTime_Animation):**
Legacy lossless QuickTime codec supporting alpha channel transparency.
**:[Theora ](https://en.wikipedia.org/wiki/Theora):**
A free open-standard lossy codec designed for the Ogg container.

### Supported Features

Section anchor. ^rst-326a144586e9fdf5

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/media/video_formats.rst#L153).

**Table — structured rows**
Table option: :header-rows: 1
Table option: :class: valign
Table option: :widths: 30 20 20 10 10
**Row 1**
**Column 1:**
Codec
**Column 2:**
Compression
**Column 3:**
Color Depth
**Column 4:**
Alpha
**Column 5:**
HDR
**Row 2**
**Column 1:**
AV1
**Column 2:**
Lossy
**Column 3:**
8, 10, 12bit
**Column 4:**
✗
**Column 5:**
[unresolved substitution: tick; see source]
**Row 3**
**Column 1:**
H.264
**Column 2:**
Lossy
**Column 3:**
8, 10bit
**Column 4:**
✗
**Column 5:**
✗
**Row 4**
**Column 1:**
H.265 / HEVC
**Column 2:**
Lossy
**Column 3:**
8, 10, 12bit
**Column 4:**
✗
**Column 5:**
[unresolved substitution: tick; see source]
**Row 5**
**Column 1:**
WEBM / VP9
**Column 2:**
Lossy
**Column 3:**
8bit
**Column 4:**
[unresolved substitution: tick; see source]
**Column 5:**
✗
**Row 6**
**Column 1:**
DNxHD
**Column 2:**
Lossy / Lossless
**Column 3:**
8bit
**Column 4:**
✗
**Column 5:**
✗
**Row 7**
**Column 1:**
DV
**Column 2:**
Lossy
**Column 3:**
8bit
**Column 4:**
✗
**Column 5:**
✗
**Row 8**
**Column 1:**
FFmpeg video codec #1
**Column 2:**
Lossless
**Column 3:**
8, 10, 12, 16bit
**Column 4:**
[unresolved substitution: tick; see source]
**Column 5:**
✗
**Row 9**
**Column 1:**
Flash Video
**Column 2:**
Lossy
**Column 3:**
8bit
**Column 4:**
✗
**Column 5:**
✗
**Row 10**
**Column 1:**
HuffYUV
**Column 2:**
Lossless
**Column 3:**
8bit
**Column 4:**
✗
**Column 5:**
✗
**Row 11**
**Column 1:**
MPEG-1
**Column 2:**
Lossy
**Column 3:**
8bit
**Column 4:**
✗
**Column 5:**
✗
**Row 12**
**Column 1:**
MPEG-2
**Column 2:**
Lossy
**Column 3:**
8bit
**Column 4:**
✗
**Column 5:**
✗
**Row 13**
**Column 1:**
MPEG-4 (DivX)
**Column 2:**
Lossy
**Column 3:**
8bit
**Column 4:**
✗
**Column 5:**
✗
**Row 14**
**Column 1:**
ProRes
**Column 2:**
Visually Lossless
**Column 3:**
8, 10bit
**Column 4:**
✗
**Column 5:**
✗
**Row 15**
**Column 1:**
PNG
**Column 2:**
Lossless
**Column 3:**
8bit
**Column 4:**
[unresolved substitution: tick; see source]
**Column 5:**
✗
**Row 16**
**Column 1:**
QuickTime Animation
**Column 2:**
Lossless
**Column 3:**
8bit
**Column 4:**
[unresolved substitution: tick; see source]
**Column 5:**
✗
**Row 17**
**Column 1:**
Theora
**Column 2:**
Lossy
**Column 3:**
8bit
**Column 4:**
✗
**Column 5:**
✗

Reference anchor: `files-audio-codecs`. ^rst-52851d4bbaae8cfa

## FFmpeg Audio Codecs

Section anchor. ^rst-a429f74ed2290942

**:No Audio:**
For video-only encoding.
**:[AAC ](https://en.wikipedia.org/wiki/Advanced_Audio_Coding):**
A standardized lossy audio codec providing better quality than MP3 at similar bit rates.
**:[AC3 ](https://en.wikipedia.org/wiki/Dolby_Digital):**
Dolby Digital audio compression format.
**:[FLAC ](https://en.wikipedia.org/wiki/FLAC):**
A free lossless audio codec reducing file size while preserving full fidelity.
**:[MP2 ](https://en.wikipedia.org/wiki/MPEG-1_Audio_Layer_II):**
A lossy audio compression format.
**:[MP3 ](https://en.wikipedia.org/wiki/MP3):**
A widely supported lossy audio compression format.
**:[Opus ](https://en.wikipedia.org/wiki/Opus_%28audio_format%29):**
A modern lossy codec designed for speech and general audio.
Intended as a successor to Vorbis.
**:[PCM ](https://en.wikipedia.org/wiki/PCM):**
Uncompressed digital audio format.
**:[Vorbis ](https://en.wikipedia.org/wiki/Vorbis):**
A free open-standard lossy audio codec comparable to AAC or MP3.

## HDR Support

Section anchor. ^rst-871898e1474d595e

Videos can be rendered using wide-gamut and HDR color spaces.

To export HDR video:

* Set Color Management Display to Rec.2100 PQ or HLG.
* Set Video Codec to H.265 / HEVC or AV1.
* Set Bit Depth to 10 or 12.

HDR videos are written with 100 nits diffuse white
to match common video player conventions.

Compatibility varies between players and devices.
10-bit PQ is generally the most compatible HDR configuration.

## Known Limitations

Section anchor. ^rst-0e8c35df09c4981a

### Video Output Size

Section anchor. ^rst-5e7b1902c91bb767

Some codecs impose output size restrictions.
For example, H.264 requires both width and height to be divisible by 2.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/media/video_formats.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/media/video_formats.html)
