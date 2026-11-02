---
title: "Color Spaces"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/color_management/color_spaces.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/color_management/color_spaces.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/color_management/color_spaces.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Color Spaces

Section anchor. ^rst-763092950b5c2e7e

Reference anchor: `color-management-linear-space`. ^rst-c268c2901990040f

## Linear Workflow

Section anchor. ^rst-03cca42907606b70

Different [Color Spaces](../../glossary/index.md#^rst-cfa5ec2cb224adbe)
are needed for rendering, display and storage of images.

Rendering and compositing is best done in a *scene linear* color space,
which corresponds more closely to nature, and makes computations more physically accurate.
Blender primarily works with scene linear colors for materials, lighting, geometry and
compositing.

However, these values do not directly correspond to human perception or the way display devices
work. Image files are also often stored in different color spaces for more efficient compression.

For a correct linear workflow, it is important to assign the correct color spaces for images
and displays. Blender will then perform conversion to and from scene linear colors.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_color-management_linear-workflow.svg).
> Figure option: :width: 100%
> Figure option: :align: center
An example of a linear workflow.

## Working Space

Section anchor. ^rst-d197ab30dcb8c386

**UI reference**
:Editor:    Properties
:Panel:     **Render Properties → Color Management → Working Space**
Reference anchor: `bpy.types.BlendFileColorspace.working_space`. ^rst-58879dbd6226a9ec

**File**
Color space used for all scene linear colors in this file, and for shader, compositing and geometry
nodes processing. The default is Linear Rec.709, while Linear Rec.2020 and ACEScg are available for
working with a wider gamut of colors and compatibility with ACES workflows.

The working space affects the colors of all data-blocks in a file, and has a significant effect on
rendering and compositing results. Generally the working space should be chosen at the start of a
project and used for all blend files.

Blender can convert between different working spaces, however this is only an approximation and
manual fix-ups are typically needed. When linking and appending data-blocks, colors are
automatically converted to match the current file.

Reference anchor: `bpy.types.ColorManagedSequencerColorspaceSettings.name`. ^rst-0a4ebd44b8e1b3e1

**Sequencer**
The color space that the [Sequencer](../../editors/video_sequencer/index.md) operates in.
By default, the Sequencer operates in sRGB space,
but it can also be set to work in Linear space like the Compositing nodes, or another color space.
Different color spaces will give different results for color correction, crossfades, and other operations.

The default supported color spaces are described in
[Built-in Color Spaces](color_spaces.md#^rst-d9e160ff99903b4e).

## Images and Video

Section anchor. ^rst-ccd79f5f3a73c1f7

When working with image and video files, Blender will automatically try to guess the right color space.
If this is not correct, the color space of the image file can be configured in the image settings.

A common situation where manual changes are needed is when working with or baking normal maps and
displacement maps. Such maps do not actually store colors, just data encoded as colors.
Those images should be marked as *Non-Color Data*.

For intermediate image files in production, it is recommended to use *OpenEXR* files.
These are always stored in scene linear color spaces, with high precision to avoid data loss.
That makes them suitable to store renders that can later be composited, color graded and
converted to different output formats.

Reference anchor: `ocio-config-default-color-spaces`. ^rst-d9e160ff99903b4e

## Built-in Color Spaces

Section anchor. ^rst-13eee99ea498db0a

Blender's OCIO configuration file is equipped by default to read/write files in these color spaces

### Display

Section anchor. ^rst-d11e26952e91f732

Color spaces for displays and image files.

- :sRGB: Standard RGB display space using Rec. 709 chromaticities and a D65 white point.
- :Rec.2020: BT.2020 2.4 Exponent EOTF Display.
- :Rec.1886: BT.1886 2.4 Exponent EOTF Display, commonly used for TVs.
- :Display P3: Apple's Display P3 with sRGB compound (piece-wise) encoding transfer function, common on Mac devices.
- :Rec.2100 PQ: For high dynamic range images and video with Rec.2020 wide gamut, up to 10000 nits.
- :Rec.2100 HLG: For high dynamic range images and video with Rec.2020 wide gamut, up to 1000 nits.
**:Rec.709-A:**
Rec.709 1.961 Exponent EOTF Display, matching the interpretation of Rec.709 video on Apple devices.
Use to match display of video files in e.g. QuickTime exactly.
Not recommended to be used for any other purpose.

### Input

Section anchor. ^rst-df9f7584e20cfedd

Color spaces to read images that are encoded in the native space of film cameras,
without conversion in external software.

Includes color spaces for Apple, ARRI, Blackmagic Design, Canon and Sony cameras.

### Linear

Section anchor. ^rst-be8839a9c5ac2f5a

Color spaces commonly used for OpenEXR files.

**:Working Space:**
The linear working space of the current blend file,
that is used by default in compositing, shader and geometry nodes.
- :Linear Rec.709: Linear BT.709 chromaticities with illuminant D65 white point.
- :Linear Rec.2020: Linear BT.2020 with illuminant D65 white point.
- :Linear Adobe RGB: Linear Adobe RGB with illuminant D65 white point.
**:ACEScg:**
An ACES color space that is designed to be used for rendering and compositing.
It uses the AP1 color primaries, a D60 white point, and a linear transfer function.
The standard working space in ACES workflows.
**:ACES2065-1:**
An ACES color space using the AP0 color primaries, a D60 white point and a linear transfer function.
This color space is meant to store and transfer data, preserving the most information possible.
Commonly used for delivery and archival in ACES workflows.
- :Linear FilmLight E-Gamut: Linear E-Gamut with illuminant D65 white point.
- :Linear DCI-P3 D65: Linear DCI-P3 with illuminant D65 white point.
- :Linear CIE-XYZ E: 1931 CIE XYZ standard with assumed illuminant E white point.
- :Linear CIE-XYZ D65: 1931 CIE XYZ with adapted illuminant D65 white point.

### Log

Section anchor. ^rst-9421ae0d124e9f81

- :ACEScc: ACES color correction space, using AP1 primaries.
- :ACEScct: ACES color correction space with toe, using AP1 primaries.
- :AgX Log: Intermediate log color space of AgX view transform.
- :Filmic Log: Intermediate log color space of Filmic view transform.

### Utility

Section anchor. ^rst-cf4cd97cf99c837e

Additional color spaces that images may commonly be stored in.

- :Gamma 1.8 Encoded Rec.709: 1.8 gamma-encoded Rec.709 with illuminant D65 white point.
- :Gamma 2.2 Encoded AP1: 2.2 gamma-encoded AP1 with ACES white point.
- :Gamma 2.2 Encoded AdobeRGB: 2.2 gamma-encoded Adobe RGB (1998) with illuminant D65 white point.
- :Gamma 2.2 Encoded Rec.709: 2.2 gamma-encoded Rec.709 with illuminant D65 white point.
- :Gamma 2.4 Encoded Rec.709: 2.4 gamma-encoded Rec.709 with illuminant D65 white point.
- :sRGB Encoded P3-D65: sRGB-encoded P3-D65 with illuminant D65 white point.
- :sRGB Encoded AP1: sRGB-encoded AP1 with ACES white point.

### View Inverse

Section anchor. ^rst-e4053cc02f3cc168

Color spaces corresponding to view transforms. These color spaces can
be used for background images that should not be affected by the view
transform, while everything else in the scene is affected.

- :ACES 1.3 sRGB: ACES 1.3 view transform
- :ACES 2.0 sRGB: ACES 2.0 view transform
- :AgX Base sRGB: AgX view transform
- :Filmic sRGB: Filmic view transform
- :Khronos PBR Neutral sRGB: Khronos PBR Neutral view transform

### Other

Section anchor. ^rst-cf72383e506307fb

**:Non-Color:**
Generic data that is not color, will not apply any color transform (e.g. normal maps or displacement maps).
**:Working Space:**
Uses the [bpy.types.BlendFileColorspace.working_space](color_spaces.md#^rst-58879dbd6226a9ec)
color space defined in the scene's color management settings.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/color_management/color_spaces.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/color_management/color_spaces.html)
