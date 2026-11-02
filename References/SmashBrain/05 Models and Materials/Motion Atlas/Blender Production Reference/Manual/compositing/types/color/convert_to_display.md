---
title: "Convert to Display Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/color/convert_to_display.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/convert_to_display.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/convert_to_display.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Convert to Display
Reference anchor: `bpy.types.CompositorNodeConvertToDisplay`. ^rst-4ddbdbcbbb4319b5

# Convert to Display Node

Section anchor. ^rst-58b7e0860aa09cb0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeConvertToDisplay.webp).
> Figure option: :align: right
> Figure option: :alt: Convert to Display Node
The *Convert to Display* node applies an [OpenColorIO](../../../render/color_management/opencolorio.md)
[display, view, and look transform](../../../render/color_management/displays_views.md)
to an image in the *scene linear* color space.
It converts linear render data into a color-accurate representation for a specific display and view
combination, following the configuration defined in the active color management settings.

This node complements the [Convert Colorspace](convert_colorspace.md) node
by supporting display-view-look combinations, which are not represented as individual color spaces
in modern OCIO configurations.
Unlike *Convert Colorspace*, this node reproduces the same color management transforms used by
the *Save As Render* option or the *Render View* display.

**Note**
This node does not provide controls for exposure, gamma, or white point.
These adjustments can be performed using dedicated compositor nodes:

- [Exposure](adjust/exposure.md)
- [Gamma](adjust/gamma.md)
- [RGB Curves](adjust/rgb_curves.md)

## Workflow

Section anchor. ^rst-15ecfdf1d1cfb976

This node is often used for additional control in color grading, replacing the
display and view transform in the color management settings.

To avoid doubling up transforms, it is recommended to:

- Add a second Convert to Display node with the Standard view transform and
Inverse enabled, as the last node in the compositing node graph.
- Set the view transform to Standard in the scene color management settings.

The compositor will then output colors in the
[working space](../../../render/color_management/color_spaces.md#^rst-58879dbd6226a9ec) as usual,
but with color grading baked in. Unlike workflows using the Raw view
transform, this works correctly with the video sequencer and OpenEXR output.

## Inputs

Section anchor. ^rst-ce73e47cb7031a2f

**Image**
The input image in *scene linear* color space to be converted.
**Invert**
Converts from display space back to *scene linear*.
Not all view transforms can be inverted exactly, so the result may differ from the original image.

## Properties

Section anchor. ^rst-c0c9f6ed41b8b907

**Display**
The target display device as defined in the current OCIO configuration.
See [Display](../../../render/color_management/displays_views.md#^rst-ad4e8abe01e9212a) for an explanation of all options.
**View**
The view transform to apply for the selected display.
See [View](../../../render/color_management/displays_views.md#^rst-16176e3f3cc9f9a2) for an explanation of all options.
**Look**
The look transform to apply.
Optional, and may be *None* depending on the configuration.
See [Look](../../../render/color_management/displays_views.md#^rst-cb2e1dc9096f46c7) for an explanation of all options.

## Outputs

Section anchor. ^rst-13fb0bc2c0dd2d03

**Image**
The color-converted image, suitable for display according to the chosen display, view, and look.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/convert_to_display.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/color/convert_to_display.html)
