---
title: "Display Mode"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/video_sequencer/preview/display/display_mode.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/preview/display/display_mode.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/preview/display/display_mode.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.SpaceSequenceEditor.display_mode`. ^rst-17187bc959fa2eff

# Display Mode

Section anchor. ^rst-495a2cdf706ecf7d

Using this pop-up, you can choose between displaying the preview image
or a scope that visualizes its color distribution.

## Image Preview

Section anchor. ^rst-4089d209f74aeddb

Previews what the final video will look like,
and lets you change the image layout using various
[tools](../toolbar.md).

## Luma Waveform

Section anchor. ^rst-8da557538e6a2ae8

This scope visualizes the luminosity (brightness) distribution of the image,
letting you see at a glance if there's enough contrast and if any areas are
under- or overexposed.

The scope works by plotting a curve for each scanline in the current video frame.
Another way of saying this is that each pixel column in the luma waveform
is a brightness histogram of the corresponding pixel column in the frame.
Specifically:

- The horizontal position of a pixel in the waveform refers to a pixel column in the frame.
- The vertical position of a pixel in the waveform refers to a brightness value,
going from 0 at the bottom to 1 at the top.
- The brightness of a pixel in the waveform indicates how many pixels in the above frame column
have the above brightness. If no pixels in the frame column have this brightness, the
waveform pixel is black. If at least three pixels in the frame column have this brightness,
the waveform pixel is white.

The examples below show two images and their corresponding luma waveforms.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_preview_display-mode_luma-waveform-example-1.png).
The various horizontal lines in the luma waveform
match the uniform-colored lines of the picture. Note that the 'gray 20%'
one-pixel width line (inside the yellow strip) is represented in the Luma waveform by a gray line.
The two lines drawing an "X" are from the two monochrome gradients.
Finally, the broken line matches the colored gradient at the bottom.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_preview_display-mode_luma-waveform-example-2.png).
The curves are quite visible. We found a luma of 80-100% for the sky,
a luma around 40% for the sea, and a luma of 10-20% for the mountains,
growing around 40% for the sunny part.

## RGB Parade

Section anchor. ^rst-a83bdc3085632bb7

Shows three waveforms -- for the red, green, and blue color channels -- instead of just one
for the overall image brightness.

## Chroma Vectorscope

Section anchor. ^rst-59924e5eeca4b1a0

This scope visualizes the color distribution of the image. Each point has:

- An angle indicating its hue.
- A distance-from-center indicating its saturation.
- A brightness indicating how many pixels in the video frame have the
above hue and saturation.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_preview_display-mode_example.jpg).
Example image.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_preview_display-mode_vectorscope.png).
Corresponding Chroma Vectorscope.

## Histogram

Section anchor. ^rst-5ad06589a4b48d94

Shows three overlapping graphs, one for each color channel. Within each graph:

- The X axis corresponds to color intensity, going from 0 on the left (black)
to 1 on the right (fully red/green/blue).
- The Y axis corresponds to number of pixels.

Use this mode to balance out the tonal range in an image.
A well-balanced image should have nice and smooth distribution of color values.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_preview_display-mode_example.jpg).
Example image.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_preview_display-mode_histogram.png).
Corresponding Histogram.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/preview/display/display_mode.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/video_sequencer/preview/display/display_mode.html)
