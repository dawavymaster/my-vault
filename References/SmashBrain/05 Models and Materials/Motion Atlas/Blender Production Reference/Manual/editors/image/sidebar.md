---
title: "Sidebar"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/image/sidebar.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/image/sidebar.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/image/sidebar.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Sidebar

Section anchor. ^rst-1880f09df49a5375

## Tool

Section anchor. ^rst-da18d38f7ac57060

Displays the settings of the active tool.

## Image

Section anchor. ^rst-aff1bfebb4b3f0a0

### Image

Section anchor. ^rst-ad56804a5235521b

Tools for working with images. See [Image Settings](image_settings.md).

### Metadata

Section anchor. ^rst-9a5f407df6b06146

Lists image metadata.

## View

Section anchor. ^rst-ffb328fcdbc94303

Reference anchor: `bpy.types.Image.display_aspect`. ^rst-febe6cb2b14050b0

Reference anchor: `bpy.types.SpaceImageEditor.show_repeat`. ^rst-d8ed73d5c3cc4b3c

### Display

Section anchor. ^rst-5085253760c7a1d9

You can set the editor's display options in this panel.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_image_sidebar_panel.png).
> Figure option: :align: right
Display panel.

**Aspect Ratio**
Display aspect for this image. Does not affect rendering.
**Repeat Image**
Tile the image so it completely fills the editor.

### Annotations

Section anchor. ^rst-17f1bb14c5c4a947

Options for the annotation tool. See [Annotations](../../interface/annotate_tool.md).

Reference anchor: `editors-image-scopes`. ^rst-eb0a709708a957b2

## Scopes

Section anchor. ^rst-a107ab9c6cb0e853

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_image_sidebar_scopes.png).
> Figure option: :align: right
Scopes in the Image Editor.

Displays different kinds of statistical information about the colors in the image.

Note that the Scopes tab is not shown if the active object is in Edit Mode
or Texture Paint Mode.

### Histogram

Section anchor. ^rst-7b3e1b0891902db0

Displays a graph of the color distribution in the image. For each color value
(such as Luminance) on the X axis, it shows the number of pixels with that value
on the Y axis.
A predominantly dark image would have the highest values toward the left side of the graph.

Use this mode to balance out the tonal range in an image.
A well-balanced image should have a nice smooth distribution of color values.

You can drag **LMB** in the histogram to adjust its vertical zoom.

**Luma**
Shows a luminosity histogram.
**RGB**
Shows the RGB (Red, Green, Blue) channels stacked on top of each other.
**R/G/B/A**
Shows a single color channel.
**Show Line**
Displays lines rather than filled shapes.

### Waveform

Section anchor. ^rst-12c0496a9d766096

Plots the color distribution for each vertical line of pixels in the image.
The X axis of the Waveform corresponds to the X axis of the image, while the Y axis
represents the range of a color component such as Luminance. The brighter
a specific point is, the more pixels in that vertical line have that color value.

**Waveform Opacity**
Opacity of the points.

**Waveform Mode**
**Luma**
Show a single Waveform plotting the luminosity distribution.
**YCbCr**
Show the Y, Cb and Cr Waveforms side by side.
**Parade**
Show the R, G and B Waveforms side by side.
**Red Green Blue**
Show the R, G and B Waveforms overlaid on top of each other.

### Vectorscope

Section anchor. ^rst-bde57ecbb0bdb3f4

Shows the color distribution in a radial fashion. The angle represents the hue,
while the distance from the center represents the saturation.

**Vectorscope Opacity**
Opacity of the points.

### Sample Line

Section anchor. ^rst-853f96f951b826f9

The *Sample Line* scope is the same as the [Histogram](sidebar.md#^rst-7b3e1b0891902db0)
but allows you to get the sample data from a line.

**Sample Line**
Used to draw a line to read the sample data from.

### Samples

Section anchor. ^rst-b30ccbd102378b96

**Full Sample**
Sample every pixel.

**Accuracy**
Proportion of image pixels to sample if *Full Sample* is disabled.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/image/sidebar.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/image/sidebar.html)
