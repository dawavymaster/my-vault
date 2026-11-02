---
title: "OpenColorIO"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/color_management/opencolorio.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/color_management/opencolorio.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/color_management/opencolorio.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# OpenColorIO

Section anchor. ^rst-18967fb050de4106

Reference anchor: `ocio-config`. ^rst-d00792367982dbd6

## ACES

Section anchor. ^rst-7da96bd93382d91e

The standard Blender configuration includes support for
[ACES ](https://www.oscars.org/science-technology/sci-tech-projects/aces)
workflows with:

* ACEScg working space
* ACES 1.3 and 2.0 view transforms
* OpenEXR images saved in the ACES2065-1 and ACEScg color spaces
* ACEScc log space for grading
* Camera input color spaces

For Blender projects, it is also possible to select an official
ACES 1.3 or 2.0 configuration in the project settings, or to download
and select a specific
[ACES configuration file ](https://github.com/AcademySoftwareFoundation/OpenColorIO-Config-ACES/releases).
Such configurations are less compatible with existing Blender assets and
add-ons, but have naming and organization more consistent with other applications.

## Environment Variables

Section anchor. ^rst-354e140e19b74bb1

OpenColorIO is designed to give a consistent user experience across
[multiple applications ](https://opencolorio.org/#supported_apps),
and for this, a single shared configuration file can be used.

Blender will use the standard `OCIO` environment variable to read an OpenColorIO configuration
other than the default Blender one. More information about how to set up such a workflow
can be found on the [OpenColorIO website ](https://opencolorio.org/).

There is also a `BLENDER_OCIO` environment variable to change the configuration
for Blender only. It is recommended to use `OCIO` when possible for compatibility
with other software and pipelines that may not be aware of `BLENDER_OCIO`. However
sometimes there are incompatibilities in configuration files that make it difficult
to share them across applications.

## Roles

Section anchor. ^rst-20a11e679097793c

**`scene_linear`**
Color space used for rendering, compositing, and storing all float precision images in memory.
**`data`**
Color space for non-color data.
**`aces_interchange`**
ACES2065-1 color space. Used to derive chromaticities of the `scene_linear` color space, for
effects such as blackbody emission.
**`cie_xyz_d65_interchange`**
Intermediate display linear color space, to connected view transforms to display color spaces.
**`color_picking`**
Defines the distribution of colors in color pickers. It is expected to
be approximately perceptually linear, have the same gamut as the *scene_linear* color space,
map 0..1 values to 0..1 values in the scene linear color space for predictable editing of materials' albedo.
**`default_sequencer`**
Default color space for the Sequencer, `scene_linear` if not specified.
**`default_byte`**
Default color space for byte precision images and files, `srgb_rec709_display` if not specified.
**`default_float`**
Default color space for float precision images and files, `scene_linear` if not specified.
**`video_rec709`**
Default interpretation of video with Rec.709 primaries and transfer function.
`sRGB` if not specified, for compatibility with common consumer video files and YouTube.
It can be set to `Rec.1886` to follow broadcast standards.

## Writing Configurations for Blender

Section anchor. ^rst-1cdae0816f1f9d12

OpenColorIO configurations do not strictly specify all information needed for Blender to work optimally.
These guidelines help ensure a configuration works well:

* Use OpenColorIO v2 `display_colorspaces` and `view_transforms` with `cie_xyz_d65_interchange`
intermediate display linear space. This is used to emulate the chosen display on the actual display.
In older configurations without this, display emulation will be disabled and wide gamut and HDR display will
not work well. Saving colorspace metadata for images and video also depends on this.
* For every display, include a view transform without tone mapping. Blender will look for a view
transform named `Standard` or `Un-tone-mapped` or the config wide `default_view_transform`.
If not found, the first view transform of the display will be used. This is more important
for OpenColorIO v1 configurations without `display_colorspaces`, to determine the color space of an image
after applying a view transform.
* Include the interop ID from the [Color Interop Forum ](https://github.com/AcademySoftwareFoundation/ColorInterop)
for every color space and display color space that you can. This helps save image and video
with correct colorspace information. Add the interop ID as an alias of the colorspace. For
OpenColor 2.5 configurations, additionally set the native `interop_id` attribute where possible.
* The `icc_profile_name` interchange attribute is supported, to embed ICC profiles when saving images.
* Mark HDR displays by setting `encoding: hdr-video` on the corresponding colorspace.
* For HDR view transforms, use `HDR 500 nits`, `HDR 1000 nits`, `HDR 2000 nits` or `HDR 4000 nits`
as part of the name to automatically determine maximum luminance for mastering display metadata.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/color_management/opencolorio.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/color_management/opencolorio.html)
